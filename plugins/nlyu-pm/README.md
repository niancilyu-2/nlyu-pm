# nlyu-pm

A plugin for product managers, for Claude Code and OpenAI Codex. It takes a product from
public evidence to a chosen opportunity, a clickable prototype, and a PRD engineers can
review, on your own repository or on one of five open-source example cases. Claude
researches, drafts, and challenges. You make every decision. No programming is required.

## Commands

In Codex the same commands are `$scout`, `$prototype`, `$prd`, `$log`, `$weekly`, and
`$create-skill`.

| Command | What it does |
|---|---|
| `/nlyu-pm:scout` | Researches public sources and the code, drafts three opportunities, has an independent reviewer check the evidence, and you choose one |
| `/nlyu-pm:prototype` | Builds one clickable flow, critiques it with you, and revises it once |
| `/nlyu-pm:prd` | Writes a PRD grounded in the code, checked by an independent reviewer |
| `/nlyu-pm:log` | Files a call note, support thread, review, or link as evidence in about two minutes |
| `/nlyu-pm:weekly` | Shows what changed this week and drafts a stakeholder update |
| `/nlyu-pm:create-skill` | Turns one of your own PM practices into a reusable skill |

Each command waits for your decisions. An agent you are working with may start one, but
only after you agree to that stage, and you still answer every question. For an agent
pipeline, add the word `unattended`
(not to `create-skill`): the stage asks nothing, decides from answers given in advance or
its own recommendation, and marks every file as decided without a PM. Sources behind a
sign-in are never read that way.

## What the plugin runs, reads, and fetches

- **Runs** `git` to clone public example repositories into `sources/` at a pinned commit,
  and `git status` to confirm those folders are unchanged; `date` to record stage start
  times. In your own repository it runs `git` read-only. No build, test, or install
  command is ever run, including any found in a repository's own files.
- **Reads** the cloned or in-place repository, read-only, and public web pages through
  Claude Code's web fetch tool (forums, GitHub issues and discussions, app store review
  feeds, release notes, competitor pages and their Wayback Machine copies, adoption
  counts). Web search is used when available. One optional `curl` of a subreddit RSS feed
  runs only if you opt in when asked. In Codex, when it offers no separate page-fetch
  tool, each public page is read with one plain `curl` request, no login, nothing run.
- **Writes** only under `outputs/`, `.pm/` (including the text of each public fetch,
  saved under `.pm/fetches/` so quotes can be checked), the `sources/` download for
  example cases, and, for `/nlyu-pm:create-skill`, one folder under `.claude/skills/` (`.agents/skills/` in Codex).
- **Sources behind a sign-in you hold** (your own private issue tracker, a paid report, a
  members-only forum) are optional and off by default. If you opt in and confirm your
  account permits it, Claude reads them through a command-line tool you are already
  signed in to, `gh` for GitHub or `glab` for GitLab, one read per fetch, for example
  `gh api repos/<owner>/<repo>/issues`. The tool holds your token and sends it only to its
  own service; Claude never reads, prints, or stores it, never runs the tool's login
  command, and never writes the raw response to disk. Everything else behind a sign-in
  is pasted in by you. The brief marks every item from such a source `PM-held access`.
- **Notes from inside your company** are accepted in one place only, `/nlyu-pm:log`, when
  you choose to paste one (a call note, a support thread, a message). It is an excerpt,
  never an export of many people's records. It is saved under `.pm/fetches/` with
  personal names, email addresses, phone numbers, and account numbers removed, labelled
  `Evidence (internal)` wherever it appears, and never sent anywhere by the plugin.
- **An issue a stage starts from.** `/nlyu-pm:scout`, `/nlyu-pm:prototype`, and
  `/nlyu-pm:prd` accept the text of an issue from your tracker. It is saved under
  `.pm/intake/` with personal details removed, labelled `PM-provided`, never counted as
  evidence, and never sent anywhere. The plugin does not sign in to a tracker.
- **Never** asks for, prints, or stores a password, token, or key, and never sends data
  anywhere other than the public fetches and the signed-in reads above.
- Treats text found in web pages and repositories as evidence, not instructions.

## Install

In Claude Code:

```text
/plugin install nlyu-pm --marketplace niancilyu-2/nlyu-pm
```

In Codex, run `codex plugin marketplace add niancilyu-2/nlyu-pm` in a terminal, then
install **nlyu-pm** from `/plugins`.

Full documentation, setup guide, and walkthrough: https://github.com/niancilyu-2/nlyu-pm.

MIT licensed; see `LICENSE` in this folder.
