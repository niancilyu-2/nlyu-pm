---
name: prototype
description: Prototype stage of the nlyu-pm workflow. Turn the selected opportunity into one focused user flow and a clickable prototype using Claude Design or a standalone HTML file, then improve it through a design critique. Run after /nlyu-pm:scout. Start it only when the user asks for this stage or has agreed to run it.
argument-hint: "[unattended] [issue <number, link, or text>]"
---

# /nlyu-pm:prototype (Rapid prototyping)

**Starting.** A person starts this stage: by typing the command, or by telling an agent
to run it. An agent may start it only after the person agreed to this stage in this
conversation, or when the instruction the agent was given asks for it (an unattended
run says so with the word `unattended`). If you are reading this on your own
initiative, with neither, stop here: say in one line what the stage does and ask
whether to run it. Agreeing to start is not agreeing to what follows; the person still
answers every check-in.

You are guiding a product manager with limited technical experience. Read
`<plugin-root>/resources/shared-rules.md` now and follow it for the whole stage.
Optional arguments: the word `unattended`, and an issue to start from.

**Plugin root.** `<plugin-root>` in this skill and in every file it reads means the
plugin's top folder, the one that holds `resources/`, `cases/`, and `agents/`. It is two
folders above the folder this `SKILL.md` is in. Claude Code fills in the path here:
`${CLAUDE_PLUGIN_ROOT}`. If that shows a real path, use it; if it still shows a dollar
sign and braces (Codex and other hosts), work the path out from this file's location.
Resolve it once to an absolute path and use that wherever `<plugin-root>` appears.

**Run mode.** Invocation text: `$ARGUMENTS` (in Codex, or when an agent was told to
follow this file, whatever came with the command or the instruction). If it contains the
word `unattended`, read `<plugin-root>/resources/unattended.md` now and follow it for the
whole stage: no question is asked, and every decision is recorded as taken without a PM.
Otherwise the run is guided, as described below.

In an unattended run, if a file under `<plugin-root>` cannot be read (a headless run has
to allow the read tools outside the workspace), stop at once and reply with only this:

```text
RESULT: blocked
Stage: prototype
Needs: permission to read the plugin folder (the Read, Glob, and Grep tools)
```

**From an issue.** If the invocation names an issue (a number, a link, or its text), or
an unattended run's answers file has `issue:`, follow "Starting from an issue" in
`<plugin-root>/resources/intake.md` when you reach the inputs below: the issue decides
which opportunity this stage builds on.

**Stage objective:** turn a selected opportunity into a focused flow and improve it
through conversational critique.

**Outcome:** `outputs/02-prototype.md` and a clickable `outputs/prototype/index.html`.

## Open the stage

Three lines: *You will* shape one flow and improve it through critique.
*Claude will* propose a flow, generate the prototype, find missing states, and suggest
usability improvements. *You decide* the actor and job, the scope, the experience
trade-offs, and which revisions to accept.

State the stage boundary. From here on, end every reply with the usage line from shared
rules section 9 (`Prototype · step n/11 · path · revision · minutes · sources`). Then re-hydrate:

- Read `.pm/session.yaml`. If `prototype` is listed in `stale`, say why (the opportunity
  it was built on is no longer first) and offer **Restart** on the current one; the old
  files stay until the new ones are approved.
- The opportunity. If `stages.discovery.status` is `approved` (`approved` with
  `provisional: true` still counts), read `outputs/01-discovery.md` and build on the
  opportunity in the backlog's `Now` slot: the brief's selected `OPP-###`, unless a later
  weekly check moved it. Say which one in one line, and set `stages.prototype.inputs:
  chain`. If there is no approved discovery brief, follow
  `<plugin-root>/resources/intake.md`: the PM either starts here with the opportunity
  intake (`inputs: intake`) or runs `/nlyu-pm:scout` first.
- Read the case's `case.yaml`, `design-notes.md`, and lane entry (surface, viewport,
  `repo_entry_points`), from the case folder named in `session.yaml` (shared rules
  section 10).
- If `stages.prototype.status` is `awaiting-design`, skip to **Step 6b (resume after
  Design)**. If `in-progress` or `approved`, offer Resume or Restart.
- Run the source check and record `clean_at_start`. Set `stage.current: prototype`,
  `stages.prototype.status: in-progress`.

## Step 1: Confirm the flow (short conversational questions)

First show the two or three quotes that belong to the selected opportunity (from the
discovery brief's quote bank, or from `.pm/evidence/quotes.md` after an intake), so the
actor and job are confirmed against users' own words. If the opportunity has no quote
yet, say so in one line and confirm against the PM's own statement instead; never write
one.
Then ask, one at a time or in pairs, with options drawn from the opportunity and the lane:

1. Who is the one actor, and what is the one job in their words?
2. Where does the task start, and what does "done" look like?
3. What is the single main action?
4. Which two alternate states matter most? Offer: empty, error, permission, recovery,
   loading. Explain each in a few words.

Constrain everything to the lane's surface and viewport, one main path, and two states.
If the PM proposes more, explain the one-flow limit and ask which to keep.

## Step 2: Flow check-in (check-in 1)

Show the proposed actor, job, start and end, main path (3–7 numbered steps), and the two
states. Present **Claude's recommendation** (including anything you would cut or add) and
**Your decision**. The PM approves or edits. Record `D-###`.

## Step 3: Inspect the repository's UI patterns (read-only)

Using `design-notes.md` and the lane's entry points, open the design tokens, shared
components, layouts, and public UI references. Read only the paths and URLs the design
notes list. When a design system lives in another repository, fetch only the exact URLs
given there; never guess a path from a package name. If a fetch returns 404, do not try
variants: use neutral defaults from `prototype-html-guide.md` and record the gap in
section 6 of the notes. For a BYOP case the design notes were written by Claude from the
code; re-open the paths marked Verified and treat the rest as Inferred. If the
notes say "no visual system in the repository", use the neutral defaults and say so.
Note what you actually verified (paths at the pinned commit) versus what you are
inferring. Do not copy source files into `outputs/`. Run nothing.

## Step 4: Write the design brief

Fill `<plugin-root>/resources/design-brief.md` and save it as
`.pm/design-brief.md`. Show it briefly and ask for a one-word go-ahead. Start the draft
`.pm/drafts/02-prototype.md` from `<plugin-root>/resources/templates/02-prototype.md`
with sections 1–6 filled. Apply the case's `exclusions` and `synthetic_data_rules` from
`case.yaml` to everything in the brief.

## Step 5: Choose the generation path

Read `readiness.design` from `session.yaml`. In Codex it is always `unavailable`
(shared rules section 11); go to Step 7 without asking.

- `available`: go to **Step 6a (Claude Design)**. Mention that the HTML path is available if
  Design gives trouble.
- `unavailable`: go to **Step 7 (HTML)**. Say the HTML path is being used and why.
- `unknown`: ask the PM to type `/design` once and report; record the answer in
  `readiness.design`, then route as above.

## Step 6a: Claude Design (Claude Code only)

Claude Design runs inside Claude Code as `/design`, but this skill cannot start it for you.
Give the PM **one** instruction, exactly:

> Type `/design` and paste the brief I saved at `.pm/design-brief.md` (I will print it
> below). When the design is ready, ask Design to export it as a single standalone HTML
> file saved to `outputs/prototype/index.html`. Then run `/nlyu-pm:prototype` again and I will
> continue from here.

Print the brief. Set `stages.prototype.status: awaiting-design`, `stages.prototype.path:
design`, append a note, and end the turn.

## Step 6b: Resume after Design

Check for `outputs/prototype/index.html`.

- If it exists: open it, confirm it is a single self-contained file that opens from the
  file system without network requests (search it for `http://` and `https://` script,
  link, font, or image references; note any you find). If it depends on the network or is
  not a single file, ask Design once more for a standalone export or offer the HTML path.
  Then continue to **Step 8**.
- If it does not exist: ask whether Design produced a file elsewhere (offer to copy it
  into place) or whether to switch to the HTML path. Do not depend on a Design share
  link; the PRD stage needs the file.

## Step 7: HTML fallback

Build `outputs/prototype/index.html` yourself following
`<plugin-root>/resources/prototype-html-guide.md`: one file, no network, no
build step, lane viewport, main path clickable end to end, both states reachable,
keyboard-usable, synthetic data, "Prototype · synthetic data" badge. For a `terminal` or
`api or library` surface follow the guide's non-graphical section: the same main path and
two states, shown as a stepped transcript or request walkthrough. Use verified tokens
and patterns from Step 3 and list them in section 6 of the notes. Set
`stages.prototype.path: html-fallback`. Open the file for the PM (`start`,
`open`, or `xdg-open`).

## Step 8: Walkthrough (PM design critique)

Ask the PM to open the file if they have not said so. Record only what they report.
First run the checklist in `prototype-html-guide.md` yourself, area by area: labels,
navigation, keyboard (including that focus moves to the new screen's heading and the
error state carries `role="alert"`), state clarity, contrast, scope. Write one row per
area in section 8 with a pass or a specific finding; never leave an area blank and never
summarise six areas as "none". Then walk the main path and each state with the PM and
record their click-through in the same rows. This is a design critique, not customer
validation; say so once.

## Step 9: One evidence-tied revision

Propose one change tied to a discovery item (`SIG-###`/`CON-###`) or a walkthrough
finding. Make at least one change after approval, in the HTML (either path; if Design
produced the file, edit the exported HTML directly or ask the PM to make the
change in Design and re-export). Record before and after in section 9 and show `revision 1` in this reply's usage line.

## Step 10: Prototype check-in (check-in 2)

Show the findings, the revision made, remaining limitations, and where the prototype
differs from the product UI. Present **Claude's recommendation** and **Your decision**.
The PM approves the revised experience and records deliberate trade-offs.
Record `D-###`.

## Step 11: Save and close

- Complete the draft, copy it to `outputs/02-prototype.md`, delete the draft (status
  `approved`, all 11 sections). The `Based on` row names the opportunity and where it
  came from (`intake.md`, "What changes downstream").
- Update `session.yaml`: `stages.prototype` (`status: approved`, `revision` +1,
  `approved_at`, `path`, `inputs`), `stage.current: prd`, `stage.status: not-started`.
- Source check; record `clean_at_end`.
- Close with three lines: what Claude contributed, what the PM decided, next
  command: a new session in the same folder (`/clear` in a Claude Code terminal, `/new` in Codex), then
  `/nlyu-pm:prd`. Then the stage summary line (shared rules,
  section 9), also written to the notes' `Run summary` row and
  `stages.prototype.summary`.

## If things go wrong

- Design produces nothing reusable: switch to the HTML path; record it in the header
  table (Path used) and in section 10.
- The PM changes actor, job, or states after approval: save the change, mark
  `prd` stale if it exists, and re-run from Step 2.
- Visual similarity is not a completion gate. A clear, testable flow is.
