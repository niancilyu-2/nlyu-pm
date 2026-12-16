# Discovery brief: <product> · <focus area>

| Field | Value |
|---|---|
| Status | draft / provisional / approved. An unattended run writes `awaiting-pm-approval (unattended)` in place of `approved` |
| Product · focus area | <case id> · <lane id> |
| User you design for · your brief | <persona> · <mandate> |
| Code snapshot | <owner/repo or folder name @ short sha> (primary; add "working tree has uncommitted changes" if true); <companion, if any> |
| Research window | <start> to <end> · fetches <n>/20 · searches <n>/8 |
| Chosen opportunity | OPP-### |
| Evidence review | <n> findings · <n> blocking, all resolved · quotes <k>/<n> verified · floor <met / not met> · outputs/01-discovery-review.md |
| Run summary | <stage summary line, written at close> |

## 1. The decision

### Chosen: OPP-### <title>
- What it is: <two sentences: who is stuck, what happens to them today, what would change>
- Why you chose it: "<the reasons you picked, plus anything you typed, verbatim>"
- What tipped the recommendation: <the lens that decided the order, one sentence; if this was not the densest opportunity, say so and why>
- Evidence: <n signals, k source types · strongest: … · counter-evidence: … · constraints: …>

### Considered and placed later
- **Next, OPP-### <title>.** <One-sentence story.> Evidence: <line>. Why not now: <one sentence>.
- **Later, OPP-### <title>.** <One-sentence story.> Evidence: <line>. Why not now: <one sentence>.

Main trade-off between the top two: <one sentence>

| Slot | Opportunity | Reasoning (one sentence) |
|---|---|---|
| Now | | |
| Next | | |
| Later | | |

## 2. What we learned

<Four or five sentences a newcomer understands: how people use this part of the product today, what keeps going wrong, who it hurts. Product terms defined at first use. Paraphrase only; no composed sentences in quotation marks. Verbatim voice belongs in 4b.>

Themes:
- <Theme A>: <one sentence> · who says so: <count and places> · fixed or open: <…> · why it matters: <…>
- <Theme B>: …
- <Theme C>: …

Who we heard from: <3 or 4 sentences: which crowds the sources sample, and who is missing>

## 3. The three opportunities in detail

### OPP-001: <title>
- For: <user> · Job: <job>
- Supported by: <SIG/CON IDs>
- In their words: <QUO IDs>
- Evidence: <n signals, k source types · strongest: … · counter-evidence: SIG-### or looked (F-###), none · constraints: …>
- Evidence strength / user impact / fit with the brief / delivery constraints / uncertainty: <one short phrase each>
- Exclusions check: <none triggered, or what and why>

### OPP-002: <title>
…

### OPP-003: <title>
…

## 4. Evidence

### 4a. Coverage
| Kind | Target | Logged | Channels used | Who those channels mostly hear from |
|---|---|---|---|---|
| Customer or community signals | 3 | | | |
| Market or competitor observations | 2 | | | |
| Official product or release signal | 1 | | | |
| Repository constraints | 2 | | | |

Queries used: <exact search terms, one per line>
Sources reached: <which kinds returned results; which were empty or unreachable; sources added, dropped, or read with PM-held access>

Triangulation (at most three decision-relevant themes):
| Theme | Forum, GitHub | Lemmy, Mastodon, HN | Reviews | Numbers, competitors, official | Recurrence (recurring / concentrated / isolated) | Same crowd? | Counter-evidence (SIG-### or "looked (F-###), none") |
|---|---|---|---|---|---|---|---|
| | SIG-### | | | | | | |

Gaps: <GAP lines or "none">
Contradictions: <one line each, citing the IDs that disagree, or "none">

### 4b. Quote bank
<Target 8 quotes across at least 3 source types. One blockquote per quote, attribution line beneath, blank line between entries. Mark partial quotes and single-voice themes.>

> "<verbatim quote, at most 40 words>"

QUO-001 · <role> · <post date> · supports SIG-### · <weight> · <URL> · accessed <date> · from F-###

> "<verbatim quote>"

QUO-002 · <role> · <post date> · supports SIG-### · <weight> · <URL> · accessed <date> · from F-###

### 4c. Evidence log
<One block per SIG-### in the research-guide format, each with its `Saved: F-###` line.>

### 4d. Repository constraints
<One block per CON-###: claim, path with line range and commit, one quoted line, implication, and `Status: to confirm with engineering`.>

## 5. Assumptions and open questions
- ASSUMPTION: <…>
- OPEN-001: <…> (who should answer; does it change scope?)

## 6. Decision record
| Check-in | Recommendation | Your decision | Reason |
|---|---|---|---|
| Research check | | | |
| Evidence review (only if a finding needed your call) | | | |
| Priority check | | | |
