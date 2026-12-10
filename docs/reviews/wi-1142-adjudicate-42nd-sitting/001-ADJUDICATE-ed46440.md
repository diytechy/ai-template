## amendment

- [MEANING] TC-071 Expected;Level;Method -> before: at Unit level, every hat brief, assembled over sentinel data outside the allowlist and through strict template variants, carries only requirement and interface content and no sentinel; an invalid slot fails; the operator override with its shipped fallback holds; and the hat vocabulary holds -> after: at Integration level, the test covers the assembled planner, critic and arbiter briefs and a whole dual-plan round. The round has a hats roster, a requirement that reaches a component, and a sentinel in each of the five spine registries, the status surface, the activity log and a self-assessment. Each brief carries only named cells (a real requirement's id, title and requirement text; an interface's id, owner, requestors, consumers, channel and data; no example row) and the round's own texts. Only the planner's briefs also carry the perspective block and the work item's component context, and the critic's and arbiter's carry neither. Each brief strictly fills the operator's override template, or the shipped template when there is no override, and an unknown or unfilled slot fails. The hat-vocabulary condition is gone -> not the same, and every cell moved the obligation. An implementation correct to the old text could put an interface's rationale into a brief and fail the new text: the old text admitted that interface content, and the new Method plants a sentinel there. The old text admitted no component context in any brief, while the new text admits it in the planner's. The new text also removes a condition and moves the test from Unit to Integration over a whole round. Not blessed, so not re-anchored, for two reasons. (1) The old condition that the hat vocabulary holds is removed and no successor is stated, so whatever part of SR-155's chain it verified may now go unverified. (2) The sentence giving the planner's briefs alone the perspective block and the component context does not say whether every planner brief must carry them or only that the planner's allowlist admits them. LLR-639 (accepted) composes the planner's brief without the block through an operator template that lacks its slot. This Method assembles a planner's brief through an operator override whose slots it does not state, and its first assembly declares no hats roster. The acceptance condition is therefore not closed. TC-071 shares docs/test/test-cases.toml with TC-751, which this sitting accepts, so the act's copy of that registry must not carry TC-071's amended text into the anchor.

VERDICT: MEANING rows=1

## Dispositions

```toml
title = "Close TC-071's amended Expected: the dropped hat-vocabulary condition and which planner briefs carry the component context"
cites = ["SR-155"]
context = """
The 42nd adjudication sitting (WI-1142) ruled TC-071's amendment MEANING and did not bless it, so TC-071 is not re-anchored.
The amended Expected drops the accepted condition that the hat vocabulary holds and names no successor.
Its sentence that the planner's briefs alone also carry the perspective block and the work item's component context can be read two ways: every planner brief must carry them, or the planner's allowlist admits them.
LLR-639 (accepted) composes the planner's brief without the block through an operator template that lacks the block's slot.
TC-071's Method assembles a planner's brief through an operator override whose slots it does not state, and its first assembly declares no hats roster.
"""
done_when = """
TC-071's Expected either restates the hat-vocabulary condition in closed terms or names the accepted row and test case that now verify it.
It states which planner briefs must carry the perspective block and the component context (for example, those composed through a template that declares the slot, with a declared roster), and that a planner brief composed through an override without the slot carries neither and still composes.
Its Method states whether the operator override declares each slot.
Keep-or-mint is settled as docs/process.md section 4 allows.
The amended row passes an amendment sitting.
"""
```

## first-acceptance

- [ACCEPT] LLR-638 -> obligation: the component-context block opens with one line naming the work item and the requirements, or the cited interfaces, it was derived from, and saying so when they reach no component. When nothing live was cited, it opens instead with a distinct line saying the work item cites no live requirement and no live interface. Components follow, ordered by requirements held, then reached interfaces owned, then lower number. Each component renders whole while the block, with every later component on one line and the lists after them, stays within 12,000 characters; the first component that would pass the bound, and every later one, renders one line with its id, name and interface and file counts. The unplaced and unknown lists follow, ten identifiers to a line. A block still over the bound keeps its lines in order while they fit and ends with a left-out count inside the bound. Nothing else in a brief that carries the block is cut -> chain: SR-254 asks for a context bounded at 12,000 characters, with each component past the bound on one line and a one-line context for a work item citing neither. LLR-635 to LLR-637 supply what is reached, what is unplaced or unknown, and the interface-only mode; LLR-639 and LLR-640 place the block and write it. This row alone decides the block's opening, order and bound, so it adds detail and does not overlap its siblings. TC-758 exercises each clause; its ordering fixture is that row's own finding below, and nothing in this row's text needs to change for it -> ready: a closed, observable rendering contract with units. It states every edge: citing neither, dead citations, reach-none, each tie-break, and overflow after summarizing. It names no implementation and no shall, copies no parent hat, and decomposes the parent's clauses rather than rewording them.
- [RETURN] TC-758 -> obligation: render derived contexts and check the following. The opening line names the derivation. Components come three-held first, then the two-interface owner, then number nine before ten. At 12,000 and 11,999 characters every component renders whole; at 12,001 the last is summarized and the block stays within the bound. Every component from the first over the bound is summarized. A block with 3,000 unknowns ends with a left-out count within 12,000. Citing-neither and dead-citation blocks open with the citing-neither line. Reach-none blocks open with their own lines, distinct from it. The planner's brief keeps a 13,000-character goal whole -> chain: it verifies SR-254 and LLR-638 and tests the bound and the citing-neither line at their boundaries. However, its Method fixes only the numbers of the third and fourth components (nine and ten). The numbers of the three-held and two-interface components are left open, and so is how many reached interfaces the three-held component owns. On a fixture the text allows, for example numbers one and two, ordering by component number alone produces the expected order, and so can ordering by interfaces owned before requirements held. Nothing renders an unplaced list longer than ten identifiers -> not ready: as written, the test does not verify LLR-638's first two ordering keys, because they are not forced apart. It also leaves the unplaced list's ten identifiers to a line unexercised. The Method must fix a fixture in which each ordering key decides against the keys after it.
- [ACCEPT] TC-751 -> obligation: the arch part, on an enabled route to a stand-in agent, launches one session and exits 0. Its brief carries the audit-critique skill verbatim, asks the session to follow the shared rules and the architecture procedure, names the findings bundle and the architecture map by path, and carries the bundle's reading. It restates no rule of the skill's in the brief or in the composing module. The brief and the answer are kept in the bundle, and the two drafts are filed. With no readable copy of the skill, the brief is refused naming the kit's copy and each agent folder's copy, and the part exits 2, launching nothing and writing no brief. The kit's copy is carried ahead of every agent copy; after it come the Claude, generic agents' and Gemini folders in that order, and an absent copy, an invalid-text copy or a folder in its place is skipped. A 20,000-character reading is carried whole; a 20,001-character one is cut to 20,000 characters with the marker; the whole file is named either way -> chain: LLR-631 (accepted, under SR-253) states exactly these clauses. Each fixture discriminates: there is a distinct copy in every folder, each skip reason is tried, the cut is tested on both sides of its boundary, and the no-copy run uses an enabled route so the pool guard cannot answer first. The mechanical-only exception is held by TC-750's bundle of built-in steps alone, and the shared guard and filing by TC-753 -> ready: it verifies everything LLR-631 says with observable outcomes, names no implementation carrier in its Expected or Method, and its Evidence lists a test for each clause.

OUTCOME: RETURN rows=3

## Dispositions

```toml
title = "TC-758: make each component-ordering key decide the order in its fixture, and exercise the unplaced list's lines of ten"
cites = ["SR-254"]
context = """
The 42nd adjudication sitting (WI-1142) returned TC-758 and accepted LLR-638.
TC-758's Method fixes only the third and fourth components' numbers (nine and ten).
Its expected order is: three requirements held, then the owner of two reached interfaces, then nine before ten.
On a fixture the text allows, ordering by component number alone produces that order, and so can ordering by interfaces owned before requirements held.
LLR-638's first two ordering keys are therefore not verified as written.
LLR-638 also renders the unplaced list ten identifiers to a line, and no fixture renders an unplaced list longer than ten.
"""
done_when = """
TC-758's Method numbers the component holding three of the work item's requirements above every other component and gives it fewer reached interfaces than the next component.
It numbers the component owning two reached interfaces above nine and ten.
With those numbers, ordering by number alone, or by interfaces owned before requirements held, fails the Expected.
It renders an unplaced list of more than ten identifiers, and its Expected states the list's lines of ten.
TC-758 is presented for first acceptance again.
"""
```

SITTING: JUDGED kinds=amendment;first-acceptance
