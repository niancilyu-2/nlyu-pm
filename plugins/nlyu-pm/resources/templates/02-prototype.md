# Prototype notes: <case name> · <lane name>

| Field | Value |
|---|---|
| Status | draft / approved. An unattended run writes `awaiting-pm-approval (unattended)` in place of `approved` |
| Based on | outputs/01-discovery.md rev <n> · OPP-###, or OPP-### (PM-provided, no discovery brief); add `· issue <id>` when the stage started from an issue |
| Path used | Claude Design / HTML fallback |
| File | outputs/prototype/index.html |
| Surface · viewport | <surface> · <w>×<h> |
| Run summary | <stage summary line, written at close> |

## 1. Actor, job, and user story
- Actor: <…> · Job: <…>
- As a <actor>, when <trigger>, I want <…> so that <…>.

## 2. Approved flow and states
- Starts when / ends when: <…> / <…>
- Main path: 1. … 2. … 3. …
- Alternate state A (<type>): <…>
- Alternate state B (<type>): <…>

## 3. Linked discovery evidence
| Flow element | Evidence or constraint |
|---|---|
| | SIG-### / CON-### |

## 4. Scope boundaries
- In: <…>
- Out: <…>

## 5. Design brief
<details>
<summary>Design brief as used to build the prototype</summary>

<Paste the brief here with every heading demoted to #### so the document outline stays intact.>

</details>

## 6. Repository UI references
| What | Path at pinned commit | Used for |
|---|---|---|

## 7. Where the prototype differs from the product UI
- <…> (deliberate / limitation)

## 8. Walkthrough findings
<One row per area. Claude checks each area first, then the PM confirms from their own click-through. "Pass" is a valid finding; an empty row is not.>
| Area | Claude's check | PM's click-through | Severity |
|---|---|---|---|
| Labels | | | |
| Navigation | | | |
| Keyboard (Tab order, Enter and Space, focus moves to the new screen's heading) | | | |
| State clarity (each state visibly different, each offers a next step, error uses role="alert") | | | |
| Contrast (body text and primary buttons at least 4.5 to 1) | | | |
| Scope (nothing from another focus area) | | | |

## 9. Revision made
- Change: <…>
- Tied to: <SIG-### / finding #>
- Before and after: <one line>

## 10. Remaining limitations
- <…>

## 11. Decision record
| Check-in | Claude recommended | PM decided | Reason / trade-off |
|---|---|---|---|
| Flow check | | | |
| Prototype check | | | |
