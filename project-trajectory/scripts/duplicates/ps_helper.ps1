# Component: CMP-007
<#
.SYNOPSIS
    The duplicate finder's PowerShell helper (WI-1153): PowerShell's own
    parser over every listed file, in one process.

.DESCRIPTION
    Run by duplicates/ps_reader.py, never by hand:

        pwsh -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass
             -File ps_helper.ps1 -ListPath <file of paths> -OutPath <json>

    -ListPath names a UTF-8 file of absolute paths, one per line. The helper
    writes UTF-8 JSON (no BOM) to -OutPath:

        {"files": {"<path as listed>": {
            "errors":    ["<line>: <message>", ...],
            "tokens":    [[kind, text, start, end, line, end_line, flags, var], ...],
            "functions": [{"name", "start", "end", "line", "end_line",
                           "params", "body_start", "body_end"}, ...]}}}

    kind is the token's TokenKind name, flags its TokenFlags as text, var a
    variable token's VariablePath.UserPath (else ""). An expandable string's
    nested tokens follow it, flattened, so a $(...) inside a string keeps its
    own tokens. A function's extent starts at its function or filter
    keyword; params lists the header's and the param() block's names.

    It reads and parses only; it runs nothing it reads.

    Implements: SR-182, LLR-676
#>
param(
    [Parameter(Mandatory = $true)][string] $ListPath,
    [Parameter(Mandatory = $true)][string] $OutPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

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

function Read-ScriptFile {
    param([string] $Path)
    $tokens = $null
    $errors = $null
    $ast = [System.Management.Automation.Language.Parser]::ParseFile($Path, [ref] $tokens, [ref] $errors)
    $list = [System.Collections.ArrayList]::new()
    foreach ($token in $tokens) { Add-Token -Token $token -List $list }
    $isFunction = { param($node) $node -is [System.Management.Automation.Language.FunctionDefinitionAst] }
    $functions = [System.Collections.ArrayList]::new()
    foreach ($fn in $ast.FindAll($isFunction, $true)) {
        $null = $functions.Add([ordered]@{
                name       = $fn.Name
                start      = $fn.Extent.StartOffset
                end        = $fn.Extent.EndOffset
                line       = $fn.Extent.StartLineNumber
                end_line   = $fn.Extent.EndLineNumber
                params     = (Get-ParameterNames -Function $fn)
                body_start = $fn.Body.Extent.StartOffset
                body_end   = $fn.Body.Extent.EndOffset
            })
    }
    $messages = [System.Collections.ArrayList]::new()
    foreach ($e in $errors) {
        $null = $messages.Add(('{0}: {1}' -f $e.Extent.StartLineNumber, $e.Message))
    }
    return [ordered]@{ errors = $messages; tokens = $list; functions = $functions }
}

$files = [ordered]@{}
foreach ($path in [System.IO.File]::ReadAllLines($ListPath, [System.Text.UTF8Encoding]::new($false))) {
    if ($path) { $files[$path] = Read-ScriptFile -Path $path }
}
$json = ConvertTo-Json -InputObject ([ordered]@{ files = $files }) -Depth 8 -Compress
[System.IO.File]::WriteAllText($OutPath, $json, [System.Text.UTF8Encoding]::new($false))
