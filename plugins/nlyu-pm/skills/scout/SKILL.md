---
name: scout
description: Discovery stage of the nlyu-pm workflow. Compare public customer, market, competitor, and repository evidence for one product, your own (BYOP) or an example case, and choose one opportunity to prototype. Run first; performs the readiness check on first use. Start it only when the user asks for this stage or has agreed to run it.
argument-hint: "[unattended] [issue <number, link, or text>]"
---

# /nlyu-pm:scout (Discovery)

**Starting.** A person starts this stage: by typing the command, or by telling an agent
to run it. An agent may start it only after the person agreed to this stage in this
conversation, or when the instruction the agent was given asks for it (an unattended
run says so with the word `unattended`). If you are reading this on your own
initiative, with neither, stop here: say in one line what the stage does and ask
whether to run it. Agreeing to start is not agreeing to what follows; the person still
answers every check-in.

You are guiding a product manager with strong product judgment and limited technical
experience. Read `<plugin-root>/resources/shared-rules.md` now and follow it for the
whole stage. Optional arguments: the word `unattended`, and an issue to start from.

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
Stage: discovery
Needs: permission to read the plugin folder (the Read, Glob, and Grep tools)
```

**From an issue.** If the invocation names an issue (a number, a link, or its text), or
an unattended run's answers file has `issue:`, follow "Starting from an issue" in
`<plugin-root>/resources/intake.md` once the product is set up: the issue sets the focus
area, the search terms, and one of the three opportunities.

**Stage objective:** use Claude to compare mixed, imperfect evidence while keeping the
prioritisation judgment with the PM.

**Outcome:** `outputs/01-discovery.md` and one PM-selected opportunity.

## Open the stage

Say, in three short lines: *You will* compare imperfect evidence and turn it into a
reasoned priority. *Claude will* find and organise public evidence, show
contradictions, identify repository constraints, and draft options. *You decide* the
problem framing, evidence quality, the selected opportunity, the roadmap order, and the
uncertainty you accept.

Then state the stage boundary from the shared rules. From here on, end every reply with
the usage line described in shared rules section 9 (during readiness use the `Setup ·
check n/8` form) (`Scout · step n/11 · fetches · searches · items · quotes · minutes · sources`).

## Step 1: Readiness and workspace

Read `.pm/session.yaml` if it exists.

- If it does not exist, or `readiness.status` is `not-run` or `blocked`: run the full
  procedure in `<plugin-root>/resources/readiness.md`, using
  `<plugin-root>/resources/workspace.md` for folder and clone steps. At the end
  ask whether to stop after setup or continue. If they stop, save and end here.
- Otherwise print `Readiness: <status> on <date>` and continue.

If `stages.discovery.status` is `in-progress` or `approved`, offer **Resume** or
**Restart** as described in `workspace.md`.

## Step 2: Choose the track and the product

The product is either the PM's own (BYOP: bring your own project or repo) or one of five
example cases. Shared rules section 10 explains how the case folder is found; the rest of
the stage reads the case the same way whichever it is. Never put more than four
candidates in one question (shared rules section 3), and no table in the reply.

- **In-repo mode** (`workspace_mode: in-repo`): the product is the repository Claude is
  running in. Say "BYOP: this repository (`<folder name>`)" in one line, set
  `case.source: custom`, and go to Step 2b.
- `.pm/case/case.yaml` already exists: offer to keep it, change its lane, or build fresh
  (`custom-case.md`, "Re-running on the same product"). If it was placed there by hand
  (no `generated: true`), set `case.source: provided`.
- `case.preselected: true`: say in one line what was chosen during setup ("During setup
  you chose Example case: Immich", or "BYOP: <origin>") and ask: keep it, or choose
  again. Keeping an example case goes to Step 3; keeping BYOP goes to Step 2b.
- **Wrapper mode**, otherwise: ask the fork question (header `Product`, "Which product do
  you want to work on?") with exactly these two options, in this order:
  1. **BYOP: bring your own project or repo.** A repository URL (any host; private works
     if this computer already has access), a folder on this computer, or a zip. Claude
     reads it, asks a few questions, and builds the case in about fifteen minutes.
  2. **Example case.** A prepared open-source product to try the workflow on: Immich,
     Plane, Home Assistant, Umbraco, or ERPNext (advanced). Research starts as soon as
     you pick a focus area.

  BYOP: set `case.source: custom` and go to Step 2b. Example case: the question tool
  shows at most four options and there are five cases, so list them in plain prose as a
  numbered list under `<plugin-root>/cases/`, in this order: Immich, Plane, Home
  Assistant, Umbraco, ERPNext. Each line is the product's name and the first sentence of
  `product_summary` from its `case.yaml`: what the product is, not who the persona is
  (the persona and the brief come with the orientation in Step 3). Do not write the
  descriptions from memory. Mark the last one "(Advanced: a larger business product, two
  repositories, more code to read)". Ask for a number or a name and wait. Then set `case.id`, `case.source: prepared`, and
  `case.dir`, and go to Step 3.

### Step 2b: Build the case (BYOP)

Follow `<plugin-root>/resources/custom-case.md` from Step A to Step J. It gets the
code (clone by URL, or read in place), asks which research sources to use (the built-in
groups, anything extra, anything behind a sign-in the PM holds) and writes
`.pm/sources.yaml`, reads the repository, asks the PM for the user, the brief, and the
focus area, derives the research feeds, writes `.pm/case/`, and ends with a case check-in
(`D-###`, `checkin: case-check`). Then continue at Step 3 with the lane already chosen.

## Step 3: Choose the lane, then orient

For an example case, first say in one line what a lane is: a focus area, one part of the
product you research for about an hour, choose one opportunity in, and prototype as a
single flow; the screen you will prototype comes from it. Then ask for the lane: one
question (header `Focus area`, "Which focus area do you want to work in?"), the three
lanes from `lanes[]`, each described by where it is used and the first sentence of its
`territory` in plain words. Never show the raw `surface` value; translate it:

| `surface` | Say |
|---|---|
| `desktop web` | in a browser on a laptop or desktop |
| `mobile web` | in a phone's browser |
| `tablet web` | in a tablet's browser |
| `mobile app` | in the product's own phone app |
| `desktop backoffice` | in the product's editing screen, in a browser on a laptop or desktop |
| `terminal` | typed at a command line |
| `api or library` | by other software, with no screen |

Product and lane are never asked in one question. For BYOP the lane was chosen in `custom-case.md` Step E.
Save `case.id`, `case.source`, `case.dir`, `case.lane`, and `case.chosen_at` to
`session.yaml`.

Before the orientation, define three words in one line each, because they recur
throughout the stage: repository (the product's source code, kept in a folder), pinned commit (a fixed
snapshot of that code from a set date), and sources clean (nothing in that folder has
changed). For BYOP, ask in one line whether they want the definitions.
Then give a short orientation from the case's `orientation.md`: what the product is in two
sentences, who the persona is (the user the PM designs for; the PM stays a PM, and the
mandate is their brief on that user's behalf), and how the chosen lane works in this product today, as a
concrete walk-through an editor or operator would recognise ("you write a page, pick the
languages it applies to, and press Save and Publish; a small confirmation appears"). Name
the two or three repository folders most relevant to the lane, and define every product
term you use. Keep it under 250 words. Do not offer opinions about what the problems are.

## Step 4: Acquire the sources

Example case: for each repository in `case.yaml` with a `clone_to`, if `<clone_to>`
already exists and `git rev-parse HEAD` inside it equals `pinned_sha`, reuse it. If it
exists but holds a different case (pre-selected during readiness, changed today), rename
it to `sources/_old-<case id>` and clone fresh, as described in `workspace.md`. Otherwise
follow the clone procedure there. Repositories with `role: web-reference` are not cloned.

BYOP: the code was obtained in Step 2b (shallow clone, or read in place). Nothing more
to fetch.

Record `sources[]` in `session.yaml` with `root` and `method`. Run the source check from
`workspace.md` (empty status for a clone, baseline for an in-place tree) and record
`clean_at_start`.

**Set up only.** If the PM said they only want the product set up (to use `/nlyu-pm:log`
or `/nlyu-pm:weekly`, or to start at a later stage), stop here. Set `stage.current: setup`,
leave `stages.discovery.status` as it is, and say in three lines that the product is set
up and what is now available: `/nlyu-pm:log` any time, `/nlyu-pm:weekly` about once a
week, `/nlyu-pm:prototype` or `/nlyu-pm:prd` starting from a short intake, or
`/nlyu-pm:scout` again for the full research pass.

Otherwise set `stage.current: discovery`, `stage.status: in-progress`,
`stages.discovery.status: in-progress`.

## Step 5: Public research pass (the source ladder)

Follow `<plugin-root>/resources/research-guide.md` exactly. Record the start time.
Read `<plugin-root>/resources/evidence-base.md` and, if `.pm/evidence/` exists, its log,
quotes, and backlog first. Signals already logged for this focus area (by
`/nlyu-pm:log`, `/nlyu-pm:weekly`, or an earlier run) count as items already collected and
keep their IDs; name how many in the source plan ("already captured: 5 notes and items").
A public address with a saved file less than seven days old is cited, not fetched again.
Tell the PM once what a rung is: one kind of public source, and the ladder is
the order you read them in. Read the `feeds:` block of the case's `case.yaml` (from
`case.dir`), and `.pm/sources.yaml` if it exists. The sources `feeds:` can hold, all
public and keyless (a source behind a sign-in lives only in `.pm/sources.yaml` as
`access: pm-held`; research guide, "Sources behind a sign-in"):

| Key in `feeds:` | What it gives |
|---|---|
| `forum_search_json`, `forum_top_json`, `forum_tag_top_json` | the product forum: search results, this year's top threads, top threads per tag |
| `github_discussions_top` | GitHub Discussions ranked by upvotes |
| `github_issues_top`, `github_issues_top_companion` | GitHub issues ranked by reactions (API); `_html` twins for when the API is rate-limited |
| `gitlab_issues_top` | GitLab issues ranked by upvotes, for a product hosted there |
| `lemmy_search`, `lemmy_communities` | Lemmy posts by search and by community, with scores |
| `mastodon_tags` | recent posts under the product's hashtags |
| `hackernews_search`, `hackernews_comments` | Hacker News stories and comments with points |
| `app_store_reviews`, `app_store_lookup` | Apple App Store review text, rating counts, current version and release notes |
| `play_store_page` | Google Play listing for the PM to open and paste reviews from; Claude does not fetch it |
| `adoption` | GitHub stars, Docker Hub pulls, PyPI or NuGet downloads |
| `wikipedia_pageviews` | monthly Wikipedia article views, a public-interest trend |
| `roadmap.own` | the product's own project boards, milestones, or roadmap page |
| `roadmap.competitor_jobs` | competitors' live job postings, a roadmap tell |
| `competitors` | competitor pricing or feature pages, today and a year ago via Wayback |
| `reddit_rss_optional` | one subreddit feed, only if you have switched it on |
| `pm_provided_public_material` | BYOP: the PM pastes public reviews or posts from pages Claude cannot fetch; logged as pasted evidence |

A key set to `null` or `[]` means that source does not exist for this case; say so once
and move on. For BYOP, several keys may be empty; say at the start of the pass which
rungs exist, so the PM knows what the research pass can and cannot deliver.

**Source plan first.** Before the first fetch, show the PM the plan as a short list in
plain words, in ladder order: one line per source that exists for this product, saying
what it is and who it mostly hears from ("the product's forum, this year's top threads:
power users and people who report bugs"), then one line naming what does not exist for
this product (no phone app, no forum, no Wikipedia article), then the budget in one line.
No table, no key names, under 150 words. For an example case this comes from `feeds:`;
for BYOP it is `feeds:` minus the drops plus the adds already recorded in
`.pm/sources.yaml` when the case was built, repeated here because research is where it
matters. Then ask once whether there is anything to add or skip (for BYOP: whether
anything has changed since the case was built), against that list (research guide,
"Adding, dropping, and reordering sources"), and accept changes at any point of the
stage. Re-read `.pm/sources.yaml` and update it, never recreate it, apply changes from
the next fetch, and say in one line what changed. The PM may add any public JSON,
HTML, or RSS source, a page they will paste from, or a public document in `.pm/inbox/`;
drop any key or rung; read some sources first; or raise the budget. The scraping limits
in the research guide apply to everything added. Pick two or three lane terms with the
PM (one question) and walk the ladder in order: forum search JSON and GitHub
(discussions by upvotes, issues by reactions), then Lemmy, Mastodon tags, and Hacker
News, then App Store reviews, then adoption numbers, then competitor pages today versus
their Wayback snapshot from a year ago, then official release notes, and only then search
snippets if `readiness.search` is `ok`. Reddit only if `readiness.reddit_rss` is true.

Respect the budget: 20 fetches, 8 searches (or the figures in `.pm/sources.yaml` if the
PM raised them; the usage line shows the current denominator), stop at 8 usable items or
when the PM says time is up. Save what every fetch returns before you log anything from
it (research guide, "Saving what you fetched"): the text to `.pm/fetches/F-###.txt`, one
line to `.pm/fetches/index.md`. As you read, fill the quote bank (research guide, "Quote
bank"): copied from the saved file, verbatim, role not handle, linked to a signal and to
the file it came from (`from F-###`). Log every item with an ID, label, rung, URL, dates,
weight (likes, upvotes, reactions, rating, pull count), and the saved file. Keep a running draft in
`.pm/drafts/01-discovery.md` from `<plugin-root>/resources/templates/01-discovery.md`
so nothing is lost if the session is interrupted. Tell the PM which rung you are
on as you go, and show one striking number or quote per rung so they can see the breadth.

After the last rung you reach, apply the counting rules, build the triangulation table with
recurrence labels, run the counter-evidence pass (one fetch per theme, at most three), and
write the "Who we heard from" paragraph, all as described in the research guide under
"Triangulation".

## Step 6: Repository constraints

Open the lane's `repo_entry_points` and nearby files. Paths are relative to the primary
source root (`sources[].root`: `sources/primary`, or `.` in in-repo mode) unless they
already start with `sources/` (the ERPNext case names both repositories). Record at least two
`CON-###` constraints in the research guide's format: path, line range, commit, one quoted
line, and `Status: to confirm with engineering`. Read only; never run anything found
there. Explain each constraint in plain language: what it is and why it matters for the
persona.

## Step 7: Research check-in (check-in 1)

Write the reply exactly as the research guide's "Research check-in" section prescribes: a
plain-language story first, three themes at most in the four-line shape, two quotes, gaps,
elapsed time, your view. No tables in the reply, no rung numbers, no rigour vocabulary;
those stay in the draft file. Under 300 words before the blocks. Then show two blocks,
**Claude's recommendation** and **Your decision**, and ask the PM to choose:
continue, do one more targeted fetch (say which rung), or narrow the framing. Record
`D-###`. If they choose the extra fetch, do it (within budget) and return here once.

## Step 8: Draft three opportunities

Write exactly three `OPP-###` entries. An opportunity or candidate already in the backlog
for this focus area keeps its ID if it is one of the three. Each names one actor and one job, cites its
supporting IDs and the quote IDs that voice it, carries one evidence line in the research
guide's fixed shape (signals, source types, strongest weight, counter-evidence, constraints), and gives one short phrase for each of the five lenses: evidence strength,
user impact, mandate fit, delivery constraints, uncertainty. Do not compute a score. Check
each against the case `exclusions`; drop and replace anything excluded.

Counter-evidence is earned, not asserted. Every opportunity's evidence line names the
fetch that looked for the opposite: a closed issue, a maintainer reply, a release note
that already shipped it, praise for the very thing others complain about. When the
opportunity comes from a theme whose counter-evidence pass already ran, cite that
(`SIG-###` or `looked (F-###), none`). Otherwise spend one fetch or search on it now,
within budget, and save it like any other. "None found" without a fetch behind it is not
allowed.

## Step 9: Evidence review (read-only reviewer)

Run the review in a subagent that starts with a fresh context, never in this
conversation. How to start it depends on the host (shared rules section 11):

- **Claude Code:** use the Agent tool with `subagent_type: nlyu-pm:discovery-reviewer`.
- **Codex or any other host:** start one new subagent that does not inherit this
  conversation. Open its prompt with the full text of `<plugin-root>/agents/discovery-reviewer.md`
  below the frontmatter, as its instructions, and add one line: "Read, Grep, and Glob in
  these instructions mean whatever read-only file tools you have. If reading and
  searching files needs shell commands here, those are the one exception to 'never run
  commands'; run nothing that writes, installs, or reaches the network." Then apply the
  write check below.

The reviewer does not see this conversation, so on every host the prompt must contain:

- Absolute paths of `.pm/drafts/01-discovery.md`, the folder `.pm/fetches/` and its
  `index.md`, and the case file (`<case.dir>/case.yaml`) for its `exclusions`.
- Absolute path of each source root and its pinned SHA, with a note when the working
  tree has uncommitted changes. In in-repo mode tell the reviewer it must not read
  `outputs/` or `.pm/` as product code and must not open anything outside the given paths.
- Case id, lane id, and whether the case is an example case or BYOP.
- The full text of `<plugin-root>/resources/discovery-review-checklist.md`.
- The instruction to return findings in the checklist's output format and to write no
  files.

**Write check (Codex and other hosts only).** Claude Code gives the reviewer read-only
tools, so nothing more is needed there. Elsewhere the reviewer is only told not to write,
so check that it did not. Just before starting it, run `touch .pm/.review-stamp` and the
source-protection check from `workspace.md` on each source root. When it returns, run the
source check again and `find outputs .pm -type f -newer .pm/.review-stamp`. Both must
show no change. If anything changed, tell the PM which files, record it in the review
file as a blocking finding against the review itself, and do not reset, delete, or
overwrite anything to hide it. If the host cannot start a subagent at all, say so in one
line, run the checklist yourself from the files only, and write
`same session (not independent)` in the review file's `Reviewer` row.

Tell the PM the review is running and what it checks, in one sentence each: every quote
against the text saved when it was fetched, every evidence label against what was
actually fetched, every constraint against the code, and a fixed coverage floor.

Write the reviewer's output into `outputs/01-discovery-review.md` using
`<plugin-root>/resources/templates/01-discovery-review.md`. Then disposition
every finding, blocking ones first, and record each disposition in that file:

- **Fix in brief.** Apply it yourself and say what changed: a quote `not found` is
  removed (or replaced from the saved file, if the words are there with the correct
  cut); a quote that `differs` is corrected to the saved text; an `Evidence` item never
  fetched becomes `Inference`; a wrong recurrence label or count is corrected; a missing
  counter-evidence fetch is made now, within budget.
- **Needs your call.** Only when the fix changes which opportunities stand (an
  opportunity loses its last quote, or an exclusion covers it). Ask the PM one question,
  record `D-###` with `checkin: evidence-review`, and apply the answer.
- **Accept with note.** Minor items only. Record why.

A blocking finding is never accepted with a note. Then tell the PM, in under 150 words:
how many quotes were checked and how many survived, what labels or counts changed, and
the floor verdict. If the verdict is `provisional required`, say now that the brief will
be saved `provisional` and which floor row failed; the PM cannot override the floor, but
can add fetches within budget and rerun the review once.

## Step 10: Priority check-in (check-in 2)

Open with one line on the review result (quotes verified, findings fixed, floor met or
not), then introduce each opportunity as a two-sentence story a newcomer understands: who is stuck,
what happens to them today, what would change, followed by its evidence line. Then
recommend a `Now / Next / Later` order with one sentence of reasoning per slot and the main
trade-off between the top two. Name the lens that tipped the order. If the recommended
`Now` is not the one with the most signal, say so in one sentence and why. Under
each slot show the strongest quote for that opportunity as a blockquote with its
attribution line, so the PM decides against real words, not only your summary. The five-lens comparison stays in the file; in the reply,
say only what tipped the order. Under 300 words before the blocks. Show **Claude's recommendation** and **Your decision**
separately. Then ask two questions with the question tool, one after the other:

1. **Which is Now?** (header `Now`) One option per opportunity, its title as the label and
   the one-sentence story as the description. Single choice.
2. **Why this one?** (header `Reason`) Multi-select on, worded "pick all that apply, or
   type your own". Exactly four options, one per lens, phrased for this product: the
   strongest evidence, the biggest user impact, the best fit for the brief, the easiest to
   deliver. The "Other" box is for the PM's own words, which they may add on top of their
   picks.

Record the reason as the picked labels joined with "; " plus anything typed, verbatim.
Record `D-###`. The PM's choice wins even if it differs from yours; note the difference
without arguing.

## Step 11: Save and close

- Complete the draft, copy it to `outputs/01-discovery.md`, delete the draft. Section 1 is
  written last and first-read: the chosen opportunity, your reason as typed, the lens that
  tipped the order, and the other two with why they were placed later. Status `approved`
  only when the review verdict was `approved allowed` and no blocking finding remains;
  otherwise `provisional`, with the reason (floor row failed, research cut short) in the
  status line and in section 4a. Fill the header's `Evidence review` row from the review
  file. Selected opportunity, assumptions, open questions, decision record.
- Update `session.yaml`: `stages.discovery` (`status: approved`, `revision` +1,
  `approved_at`, `selected_opportunity`, `provisional`, `review`), `stage.current: prototype`,
  `stage.status: not-started`.
- Append this run's signals, constraints, and quotes to the evidence base, and write the
  three opportunities to the backlog with their slots, `Origin: discovery brief rev n`,
  and the decision ID (`evidence-base.md`). Items that were already there are not
  duplicated.
- Run the source check again; record `clean_at_end`.
- Close with three lines: what Claude contributed, what the PM decided, and the
  next command: a new session in the same folder (`/clear` in a Claude Code terminal, `/new` in Codex), then
  `/nlyu-pm:prototype`. Then the stage summary line (shared
  rules, section 9), also written to the brief's `Run summary` row and
  `stages.discovery.summary`.

## If things go wrong

- Web unavailable mid-stage: log the gap, continue with repository constraints and any
  items already collected, and save a `provisional` file. Never fabricate a source.
- The reviewer agent fails to start or returns nothing usable: say so, run the quote
  check yourself (grep each quote in its saved file) and record in the review file that
  the review was self-run; the floor still applies.
- The GitHub API returns 403 or 429: switch to the `_html` templates in `feeds:` at once;
  everyone on the same network shares one address and the limit. Any other rung that refuses or
  rate-limits: log `GAP` and move to the next. Do not retry in a loop.
- GitHub unreachable for cloning: use the offline copy path in `workspace.md`.
- Source folder changed: follow the source-protection steps in `workspace.md`; do not
  reset it.
- The PM wants a different case or lane after research began: confirm, mark
  discovery as restarting, keep the old file until the new one is approved.
- A source with PM-held access returns 401 or 403, or its command-line tool is not signed
  in: say so once, do not retry, offer the paste route, log `GAP`. Never ask for the
  secret and never print it.
- BYOP with almost no public footprint: say so at the start of Step 5, not at the
  end. Walk the rungs that exist, lean on repository constraints, competitors, and any
  public material the PM pastes, and save the brief as `provisional` with the gap stated
  in section 4a. The opportunities are still real; the evidence lens is simply weaker.
- In-repo mode and HEAD has moved since the case was built: note the new commit under
  `sources[].moved_to`, cite the current commit in new constraints, and continue.
