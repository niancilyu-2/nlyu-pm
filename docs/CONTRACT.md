# Building on nlyu-pm

For tools and agent systems that start the stages or read what they write. This page
says what you can rely on. The same facts are in
[`plugins/nlyu-pm/contract.json`](../plugins/nlyu-pm/contract.json), which ships inside
the installed plugin, so a script can read them.

## What is stable

The skill names, the output file names, the status words, the ID prefixes, and the shape
of the PRD's handoff tables. A release check compares `contract.json` with the skills
and templates on every pull request, so the file cannot drift from what the plugin does.

`contract` is a whole number. It goes up only when something listed here is renamed or
removed. New skills, files, rows, or columns can be added without changing it.

Everything under `.pm/` is the plugin's own working state. Read it if you like, but it
can change between versions.

## Finding the plugin

It is installed when `contract.json` is in the plugin folder, or when a skill named
`nlyu-pm:scout` (`$scout` in Codex) is listed. `plugin_version` in that file is the
installed version.

## Starting a stage

| Who starts it | How |
|---|---|
| A person | Types `/nlyu-pm:scout`, or `$scout` in Codex |
| An agent, with a person present | Asks first ("Shall I run scout now?"), then starts the skill itself on a yes. The person still answers every check-in |
| A pipeline, with nobody present | Adds the word `unattended`. See [UNATTENDED.md](UNATTENDED.md) |

Each skill stops and asks if an agent loads it without one of these.

Scout, prototype, and PRD can start from an issue in your tracker: pass
`issue <number, link, or text>` with the command, for example
`/nlyu-pm:prd issue 412: Dashboard cannot filter by region`, followed by the issue's
text. The plugin never signs in to a tracker, so give it the title and body unless the
issue is a public page. The issue is treated as a request, not as evidence.

## Files and statuses

Files are written to `outputs/`, or to `pm-outputs/` when `outputs/` already held other
files.

| Stage | File | Status words |
|---|---|---|
| Scout | `01-discovery.md`, `01-discovery-review.md` | `draft`, `provisional`, `awaiting-pm-approval`, `approved` |
| Prototype | `02-prototype.md`, `prototype/index.html` | `draft`, `awaiting-pm-approval`, `approved` |
| PRD | `03-prd.md`, `03-prd-review.md` | `draft`, `awaiting-pm-approval`, `ready-for-engineering-review` |
| Weekly | `weekly/<year>-W<week>.md` | `complete`, `provisional` |

The status is the first word of the `Status` row in the file's header table. Anything in
brackets after it is detail.

A PM signed the file off only when the status is `approved`, or
`ready-for-engineering-review` for the PRD. `awaiting-pm-approval` means an unattended
run produced it and no PM has confirmed it; it passed the same review, but nobody made
the product decisions. `provisional` means the evidence was thin or the run was cut
short.

When a stage restarts for a different issue, the earlier files move to
`archive/<issue id or date>/`.

## The PRD is the handoff

There is no separate handoff file. `03-prd.md` keeps a fixed shape so you can file the
work straight from it.

**Header table.** One row each: `Status`, `Approved`, `Approved by` (`PM` or `none`),
`Revision`, `Product · case lane`, `Issue` (the issue the stage started from, or
`none`), `Source commits`, `Based on`, `Review`, `Run summary`.

**Tables.** Each sits under the line shown, with these columns in this order. No cell
contains a `|` character.

| Table | Under | Columns |
|---|---|---|
| Requirements | `## 4. Functional requirements` | ID, Requirement, Priority (must / should / could), Traces to |
| Acceptance criteria | `## 5. Acceptance criteria` | ID, Given / when / then, Verifies |
| Open questions | `Open questions:` in section 10 | ID, Question, Owner (product / engineering), Blocking (yes / no), Changes scope (yes / no), Bears on |
| Constraints | `### Feasibility read` in Appendix A | Constraint, Where (path, lines, commit), Re-checked in this stage, What it means for this PRD, Status |
| Touchpoints | `Code touchpoints:` in Appendix A | Path, What it is, Label, Requirements |

**Splitting it into issues.** A split that works:

- One issue per `REQ-###`, or per group of requirements that touch the same files.
- Each `AC-###` goes with the requirement in its `Verifies` column. Copy the text word
  for word.
- A requirement's files are the touchpoint rows that name it. Two requirements that
  share a path should not be worked on at the same time.
- An open question goes to the issues named in `Bears on`. One with `Blocking: yes` and
  owner `product` means the PRD is still a `draft`.
- Non-goals and the scope boundary, in section 2, apply to every issue.

Paths are relative to the product's source root. A touchpoint labelled `Inferred` was
not opened; check it before relying on it. Architecture, design, and estimates are left
to engineering on purpose.

## IDs

`SIG` signals, `QUO` quotes, `CON` constraints, `OPP` opportunities, `REQ` requirements,
`AC` acceptance criteria, `OPEN` open questions, `D` decisions. Each is the prefix, a
hyphen, and three digits, and none is reused within a workspace.

## Unattended runs

An unattended stage ends its last reply with a block that starts `RESULT:` and is one of
`complete`, `provisional`, `draft`, `needs-input`, or `blocked`.
[UNATTENDED.md](UNATTENDED.md) has the commands, the answers file, and the limits.
