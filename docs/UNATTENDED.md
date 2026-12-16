# Running without a person

For agent pipelines. Add the word `unattended` to a stage command and the stage asks
nothing. It takes each decision from answers you give in advance or from its own
recommendation, records which, and saves every file as
`awaiting-pm-approval (unattended)` so nobody mistakes it for a PM's decision.

Without the word nothing changes: a PM answers each check-in, as before.

It works for scout, prototype, prd, weekly, and log. The skill builder needs a person.

## Start a run

Run one stage per session, in the same folder each time. The folder is either empty or
the top folder of the repository that is the product.

**Claude Code, headless.** Install once, then run each stage:

```bash
claude plugin install nlyu-pm --marketplace niancilyu-2/nlyu-pm
```

```bash
claude -p "/nlyu-pm:scout unattended" --permission-mode acceptEdits --allowedTools "Read" "Glob" "Grep" "WebFetch" "WebSearch" "Agent" "Bash(git *)" "Bash(date *)" "Bash(touch *)" "Bash(find *)"
```

Then `/nlyu-pm:prototype unattended` and `/nlyu-pm:prd unattended` the same way.

Nobody is there to approve a prompt, so the list has to cover what the stage does:

- **Required: `Read`, `Glob`, `Grep`.** The stage reads its own rule files from the
  plugin's install folder, which is outside your workspace. Without these it stops at
  the first step with `RESULT: blocked`.
- **Required: `WebFetch`, the four `Bash` entries, and file edits** (`acceptEdits`).
  They cover the research, `git`, and writing under `outputs/` and `.pm/`.
- **Recommended: `WebSearch` and `Agent`.** Without search, research uses fetch alone.
  Without `Agent`, the stage runs the review itself and the review file says so.
- **Optional: `"Bash(curl *)"`.** Only for a setup with no web fetch tool.

Write access to `.claude/` is not needed. Only the skill builder writes there, and it
does not run unattended.

**Codex.**

```bash
codex exec '$scout unattended'
```

**A worker agent in a swarm.** Tell the worker to run the stage unattended, for example
"run `/nlyu-pm:scout unattended` in `<workspace folder>`". It starts the skill itself. On
a host without skills, point it at the file: "Read
`plugins/nlyu-pm/skills/scout/SKILL.md` in a clone of this repository and follow it,
unattended". Run each stage as a top-level agent where you can. A worker that cannot
start its own subagent runs the evidence review itself, and the review file then says
"same session (not independent)".

## Answer questions in advance

Put the answers in `.pm/run.yaml` in the workspace, or say them in the instruction. Every
key is optional. Anything you leave out, the stage decides and records as its own.

```yaml
operator: "acme-factory"        # who answers for this run; copied into every decision
product: plane                  # an example case id, a repository URL, or a folder or archive path
focus_area: "work item intake"  # an example case's focus area, or your own words
persona: null                   # your own product: the user to design for
mandate: null                   # your own product: the brief, one line
competitors: []                 # your own product: names or page addresses
exclusions: []                  # anything out of bounds
setup_only: false               # scout: set the product up and stop before research; take it out for the next run
restart: false                  # redo a stage that is already approved
opportunity: null               # prototype or PRD with no discovery brief
flow: null                      # PRD with no prototype
issue: null                     # start from a tracker issue: a public link, or id, title, and text (below)
answers: {}                     # any other question, by its header, for example `Now: OPP-002`
```

An issue that is not a public page is given in full:

```yaml
issue:
  id: "412"
  title: "Dashboard cannot filter by region"
  text: |
    Operations leads export the dashboard every week because it cannot be
    narrowed to one region.
```

In an empty folder `product` is required. Inside a repository, that repository is the
product and the file can be left out altogether.

## What comes back

The files are the same as in a guided run: `outputs/01-discovery.md`,
`outputs/prototype/index.html`, `outputs/03-prd.md`, and the rest. Each stage ends its
last reply with a block a pipeline can read:

```text
RESULT: complete | provisional | draft | needs-input | blocked
Stage: discovery
Files: outputs/01-discovery.md, outputs/01-discovery-review.md
Decisions: D-004 to D-007 (1 operator, 3 agent)
Next: /nlyu-pm:prototype unattended, in a new session
Needs: only for needs-input or blocked, what to supply or fix
```

`.pm/session.yaml` holds the same state, with every decision and who took it.

Where a guided run writes `approved` or `ready-for-engineering-review`, an unattended
run writes `awaiting-pm-approval (unattended)`, and the PRD's `Approved by` row says
`none`. A tool that waits for a PM's sign-off should look for those two words and will
not find them until a PM confirms the run. [CONTRACT.md](CONTRACT.md) lists every file
name, status word, and PRD table a tool can rely on.

## What it will not do

- Read a source behind a sign-in, or the Reddit feed. Those need a person's consent.
- Work in a folder that is neither empty nor the top of a repository.
- Go over the research budget, skip a reviewer, or lower the evidence floor. A thin
  brief is saved as `provisional`.
- Settle a product question the evidence does not answer. The PRD is saved as `draft`
  with the question open.
- Move the top opportunity during a weekly run. It writes the recommendation and waits.

## Handing back to a PM

Run the same stage without the word. It lists the decisions the agent took and offers
to confirm them, restart with the PM deciding, or leave the files as they are.

The full rules are in
[`plugins/nlyu-pm/resources/unattended.md`](../plugins/nlyu-pm/resources/unattended.md).
