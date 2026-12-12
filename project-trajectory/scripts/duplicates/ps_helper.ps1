# Component: CMP-007
<#
.SYNOPSIS
    The PowerShell helper of the duplicate finder (WI-1153) and the
    complexity census (WI-1157): PowerShell's own parser over every listed
    file, in one process.

.DESCRIPTION
    Run by duplicates/ps_reader.py, never by hand:

        pwsh -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass
             -File ps_helper.ps1 -ListPath <file of paths> -OutPath <json>

    -ListPath names a UTF-8 file of absolute paths, one per line. The helper
    writes UTF-8 JSON (no BOM) to -OutPath:

        {"files": {"<path as listed>": {
            "lines":     <the file's line count>,
            "errors":    ["<line>: <message>", ...],
            "tokens":    [[kind, text, start, end, line, end_line, flags, var], ...],
            "functions": [{"name", "start", "end", "line", "end_line",
                           "params", "body_start", "body_end",
                           "top", "cognitive", "sloc"}, ...]}}}

    kind is the token's TokenKind name, flags its TokenFlags as text, var a
    variable token's VariablePath.UserPath (else ""). An expandable string's
    nested tokens follow it, flattened, so a $(...) inside a string keeps its
    own tokens. A function's extent starts at its function or filter
    keyword; params lists the header's and the param() block's names.

    The complexity census's fields (WI-1157), from the same parse: lines is
    the file's line count as PowerShell decoded it (the end of input's line,
    less one when the text ends in a line break), so the census never
    decodes a PowerShell file itself; top is true for a function inside no
    other function or class method (it gets a census row); sloc counts the
    lines of its extent that hold a token other than a comment, a newline, a
    line continuation or the end of input, a token spanning lines (a
    here-string) counting each of its lines that is not blank; cognitive is
    its SonarSource cognitive complexity, every node under it scored:

      * if: 1 plus nesting, and 1 for each elseif and for an else;
      * for, foreach, while, do-while, do-until, each catch, trap, the
        ternary and switch: 1 plus nesting (a whole switch once, whatever
        its case count);
      * -and, -or, -xor: 1 for each run of one operator, a run being a
        binary expression whose parent is not one with the same operator
        (so a parenthesis starts a new run);
      * a break or continue to a label, and a command calling the measured
        function by its own name (direct recursion): 1 flat, no nesting;
      * nesting counts the enclosing structures whose nested part holds the
        node: the clause bodies and else of an if, a loop's body, a switch's
        clause bodies and default, a catch or trap body, a ternary's two
        arms, and every script block and nested function, which take the
        nesting increment and no base increment. A condition is not nested.

    It reads and parses only; it runs nothing it reads.

    Implements: SR-182, LLR-676, SR-183, LLR-646
#>
param(
    [Parameter(Mandatory = $true)][string] $ListPath,
    [Parameter(Mandatory = $true)][string] $OutPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$script:Layout = @('Comment', 'NewLine', 'LineContinuation', 'EndOfInput')
$script:Loops = @('ForStatementAst', 'ForEachStatementAst', 'WhileStatementAst', 'DoWhileStatementAst', 'DoUntilStatementAst')
$script:Branching = $script:Loops + @('IfStatementAst', 'SwitchStatementAst', 'CatchClauseAst', 'TrapStatementAst', 'TernaryExpressionAst')
$script:Logical = @('And', 'Or', 'Xor')
$script:Jumps = @('BreakStatementAst', 'ContinueStatementAst')

function Get-VariableName {
    param($Token)
    if ($Token -is [System.Management.Automation.Language.VariableToken]) {
        return $Token.VariablePath.UserPath
    }
    return ''
}

function Add-Token {
    param($Token, [System.Collections.ArrayList] $List)
    $extent = $Token.Extent
    $row = @(
        $Token.Kind.ToString(), $Token.Text,
        $extent.StartOffset, $extent.EndOffset,
        $extent.StartLineNumber, $extent.EndLineNumber,
        $Token.TokenFlags.ToString(), (Get-VariableName -Token $Token)
    )
    $null = $List.Add($row)
    if ($Token -is [System.Management.Automation.Language.StringExpandableToken]) {
        if ($null -ne $Token.NestedTokens) {
            foreach ($inner in $Token.NestedTokens) {
                Add-Token -Token $inner -List $List
            }
        }
    }
}

function Get-ParameterNames {
    param($Function)
    $names = [System.Collections.ArrayList]::new()
    if ($null -ne $Function.Parameters) {
        foreach ($p in $Function.Parameters) { $null = $names.Add($p.Name.VariablePath.UserPath) }
    }
    if ($null -ne $Function.Body.ParamBlock) {
        foreach ($p in $Function.Body.ParamBlock.Parameters) {
            $null = $names.Add($p.Name.VariablePath.UserPath)
        }
    }
    return , $names
}

# --- the complexity census's metrics (WI-1157) -------------------------------

function Get-NestedRegion {
    # The parts of $Node whose code stands one nesting level deeper than it.
    param($Node)
    $clauses = @()
    if ($Node.GetType().Name -in 'IfStatementAst', 'SwitchStatementAst') {
        $clauses = @($Node.Clauses | ForEach-Object { $_.Item2 })
    }
    switch ($Node.GetType().Name) {
        'IfStatementAst' { return $clauses + @($Node.ElseClause) }
        'SwitchStatementAst' { return $clauses + @($Node.Default) }
        'TernaryExpressionAst' { return @($Node.IfTrue, $Node.IfFalse) }
        'ScriptBlockExpressionAst' { return @($Node) }
        'FunctionDefinitionAst' { return @($Node) }
        'CatchClauseAst' { return @($Node.Body) }
        'TrapStatementAst' { return @($Node.Body) }
        { $script:Loops -contains $_ } { return @($Node.Body) }
    }
    return @()
}

function Test-Within {
    param($Node, $Region)
    return $null -ne $Region -and $Region.Extent.StartOffset -le $Node.Extent.StartOffset -and $Node.Extent.EndOffset -le $Region.Extent.EndOffset
}

function Get-Nesting {
    # How many structures between $Node and $Root hold $Node in a nested part.
    param($Node, $Root)
    $level = 0
    for ($up = $Node.Parent; -not [object]::ReferenceEquals($up, $Root); $up = $up.Parent) {
        $held = @(Get-NestedRegion -Node $up | Where-Object { Test-Within -Node $Node -Region $_ })
        $level += [int]($held.Count -gt 0)
    }
    return $level
}

function Get-FlatArms {
    # An if's elseif and else arms: 1 each, with no nesting increment.
    param($Node)
    if ($Node -isnot [System.Management.Automation.Language.IfStatementAst]) { return 0 }
    return $Node.Clauses.Count - 1 + [int]($null -ne $Node.ElseClause)
}

function Get-RunStart {
    # 1 for a logical operator that starts a run of its kind, else 0.
    param($Node)
    $op = $Node.Operator.ToString()
    $parent = $Node.Parent
    $continues = $parent -is [System.Management.Automation.Language.BinaryExpressionAst] -and $parent.Operator.ToString() -eq $op
    return [int]($script:Logical -contains $op -and -not $continues)
}

function Get-FlatIncrement {
    # A jump to a label, or a call of $Root by its own name: 1, no nesting.
    param($Node, $Root)
    if ($script:Jumps -contains $Node.GetType().Name) { return [int]($null -ne $Node.Label) }
    if ($Node -is [System.Management.Automation.Language.CommandAst]) {
        return [int]($Node.GetCommandName() -eq $Root.Name)
    }
    return 0
}

function Get-Increment {
    param($Node, $Root)
    $kind = $Node.GetType().Name
    if ($script:Branching -contains $kind) {
        return 1 + (Get-Nesting -Node $Node -Root $Root) + (Get-FlatArms -Node $Node)
    }
    if ($kind -eq 'BinaryExpressionAst') { return Get-RunStart -Node $Node }
    return Get-FlatIncrement -Node $Node -Root $Root
}

function Measure-Cognitive {
    param($Function)
    $total = 0
    foreach ($node in $Function.FindAll({ $true }, $true)) {
        if (-not [object]::ReferenceEquals($node, $Function)) {
            $total += Get-Increment -Node $node -Root $Function
        }
    }
    return $total
}

function Get-CodeLines {
    # The set of line numbers a token other than layout or a comment touches,
    # a token spanning lines touching those of its lines that are not blank.
    param($Tokens)
    $lines = [System.Collections.Generic.HashSet[int]]::new()
    foreach ($token in $Tokens | Where-Object { $script:Layout -notcontains $_.Kind.ToString() }) {
        $pieces = $token.Extent.Text -split '\r\n|\r|\n'
        foreach ($i in 0..($pieces.Count - 1)) {
            if ($pieces[$i].Trim()) { $null = $lines.Add($token.Extent.StartLineNumber + $i) }
        }
    }
    return , $lines
}

function Measure-Lines {
    # The file's line count: the end of input's line, less one after a final line break.
    param($Ast, $Tokens)
    $text = $Ast.Extent.Text
    if ($text.Length -eq 0) { return 0 }
    return $Tokens[-1].Extent.StartLineNumber - [int]($text[-1] -in "`r", "`n")
}

function Measure-Sloc {
    param($Function, $CodeLines)
    $span = $Function.Extent.StartLineNumber..$Function.Extent.EndLineNumber
    return @($span | Where-Object { $CodeLines.Contains($_) }).Count
}

function Test-TopLevel {
    param($Function)
    for ($up = $Function.Parent; $null -ne $up; $up = $up.Parent) {
        if ($up -is [System.Management.Automation.Language.FunctionDefinitionAst] -or $up -is [System.Management.Automation.Language.FunctionMemberAst]) {
            return $false
        }
    }
    return $true
}

# --- one file ----------------------------------------------------------------

function New-FunctionRecord {
    param($Function, $CodeLines)
    return [ordered]@{
        name       = $Function.Name
        start      = $Function.Extent.StartOffset
        end        = $Function.Extent.EndOffset
        line       = $Function.Extent.StartLineNumber
        end_line   = $Function.Extent.EndLineNumber
        params     = (Get-ParameterNames -Function $Function)
        body_start = $Function.Body.Extent.StartOffset
        body_end   = $Function.Body.Extent.EndOffset
        top        = (Test-TopLevel -Function $Function)
        cognitive  = (Measure-Cognitive -Function $Function)
        sloc       = (Measure-Sloc -Function $Function -CodeLines $CodeLines)
    }
}

function Read-ScriptFile {
    param([string] $Path)
    $tokens = $null
    $errors = $null
    $ast = [System.Management.Automation.Language.Parser]::ParseFile($Path, [ref] $tokens, [ref] $errors)
    $list = [System.Collections.ArrayList]::new()
    foreach ($token in $tokens) { Add-Token -Token $token -List $list }
    $codeLines = Get-CodeLines -Tokens $tokens
    $isFunction = { param($node) $node -is [System.Management.Automation.Language.FunctionDefinitionAst] }
    $functions = [System.Collections.ArrayList]::new()
    foreach ($fn in $ast.FindAll($isFunction, $true)) {
        $null = $functions.Add((New-FunctionRecord -Function $fn -CodeLines $codeLines))
    }
    $messages = [System.Collections.ArrayList]::new()
    foreach ($e in $errors) {
        $null = $messages.Add(('{0}: {1}' -f $e.Extent.StartLineNumber, $e.Message))
    }
    $lines = Measure-Lines -Ast $ast -Tokens $tokens
    return [ordered]@{ lines = $lines; errors = $messages; tokens = $list; functions = $functions }
}

$files = [ordered]@{}
foreach ($path in [System.IO.File]::ReadAllLines($ListPath, [System.Text.UTF8Encoding]::new($false))) {
    if ($path) { $files[$path] = Read-ScriptFile -Path $path }
}
$json = ConvertTo-Json -InputObject ([ordered]@{ files = $files }) -Depth 8 -Compress
[System.IO.File]::WriteAllText($OutPath, $json, [System.Text.UTF8Encoding]::new($false))
