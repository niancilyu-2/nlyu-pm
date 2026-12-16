#!/usr/bin/env python3
"""Consistency checks for the nlyu-pm repository. No dependencies.

Run from anywhere: python3 scripts/check_release.py
Exits 1 and lists every problem if the version, the skill list, the
per-skill host files, or the published contract have drifted apart.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "nlyu-pm"
problems = []


def fail(msg):
    problems.append(msg)


def read(path):
    return path.read_text(encoding="utf-8")


def load(path):
    try:
        return json.loads(read(path))
    except (OSError, ValueError) as exc:
        fail(f"{path.relative_to(ROOT)}: cannot read as JSON ({exc})")
        return {}


# --- 1. One version everywhere -------------------------------------------
claude_market = load(ROOT / ".claude-plugin" / "marketplace.json")
codex_market = load(ROOT / ".agents" / "plugins" / "marketplace.json")
claude_plugin = load(PLUGIN / ".claude-plugin" / "plugin.json")
codex_plugin = load(PLUGIN / "plugin.json")
readme = read(ROOT / "README.md")
changelog = read(ROOT / "CHANGELOG.md")

banner = re.search(r"^║\s+v(\d+\.\d+\.\d+) ·", readme, re.M)
top_entry = re.search(r"^## (\d+\.\d+\.\d+)", changelog, re.M)
versions = {
    ".claude-plugin/marketplace.json metadata.version": claude_market.get("metadata", {}).get("version"),
    ".claude-plugin/marketplace.json plugins[0].version": (claude_market.get("plugins") or [{}])[0].get("version"),
    "plugins/nlyu-pm/.claude-plugin/plugin.json version": claude_plugin.get("version"),
    "plugins/nlyu-pm/plugin.json version": codex_plugin.get("version"),
    "README.md banner": banner.group(1) if banner else None,
    "CHANGELOG.md top entry": top_entry.group(1) if top_entry else None,
}
if len(set(versions.values())) != 1 or None in versions.values():
    fail("versions disagree:\n" + "\n".join(f"      {v}  {k}" for k, v in versions.items()))

# --- 2. Marketplaces point at the plugin ----------------------------------
for name, market in ((".claude-plugin", claude_market), (".agents/plugins", codex_market)):
    for entry in market.get("plugins", []):
        src = entry.get("source")
        path = src.get("path") if isinstance(src, dict) else src
        if not path or not (ROOT / path).is_dir():
            fail(f"{name}/marketplace.json: plugin source {path!r} is not a folder")

# --- 3. Every skill carries what both hosts need --------------------------
skills = sorted(p.name for p in (PLUGIN / "skills").iterdir() if p.is_dir())
shared_rules = read(PLUGIN / "resources" / "shared-rules.md")
host_section = shared_rules[shared_rules.find("## 11."):]

for skill in skills:
    folder = PLUGIN / "skills" / skill
    rel = folder.relative_to(ROOT)
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        fail(f"{rel}: no SKILL.md")
        continue
    text = read(skill_md)
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    front = front.group(1) if front else ""
    if not re.search(rf"^name: {re.escape(skill)}$", front, re.M):
        fail(f"{rel}/SKILL.md: frontmatter name is not '{skill}'")
    if re.search(r"^disable-model-invocation: true$", front, re.M):
        fail(f"{rel}/SKILL.md: sets 'disable-model-invocation: true'; an agent must be able to start a stage once the person agrees")
    if "**Starting.**" not in text:
        fail(f"{rel}/SKILL.md: missing the 'Starting' paragraph (who may start the stage)")
    if "**Plugin root.**" not in text or "${CLAUDE_PLUGIN_ROOT}" not in text:
        fail(f"{rel}/SKILL.md: missing the 'Plugin root' paragraph that resolves <plugin-root>")
    if text.count("${CLAUDE_PLUGIN_ROOT}") > 1:
        fail(f"{rel}/SKILL.md: uses ${{CLAUDE_PLUGIN_ROOT}} outside the 'Plugin root' paragraph; write <plugin-root>")
    policy = folder / "agents" / "openai.yaml"
    if not policy.is_file() or not re.search(r"^\s+allow_implicit_invocation:\s*true\b", read(policy), re.M):
        fail(f"{rel}/agents/openai.yaml: missing or lacks 'allow_implicit_invocation: true' (Codex: an agent may start the stage)")
    if f"`/nlyu-pm:{skill}`" not in host_section or f"`${skill}`" not in host_section:
        fail(f"shared-rules.md section 11: host table does not list /nlyu-pm:{skill} and ${skill}")
    if "**Run mode.**" not in text or "unattended" not in text:
        fail(f"{rel}/SKILL.md: missing the 'Run mode' paragraph (guided or unattended)")
    if not (ROOT / "docs" / "skills" / f"{skill}.md").is_file():
        fail(f"docs/skills/{skill}.md: no page for this skill")
    if f"docs/skills/{skill}.md" not in readme:
        fail(f"README.md: no link to docs/skills/{skill}.md")

if not (PLUGIN / "resources" / "unattended.md").is_file():
    fail("plugins/nlyu-pm/resources/unattended.md: missing")

count = re.search(r"^║\s+(\d+) skills ·", readme, re.M)
if not count or int(count.group(1)) != len(skills):
    fail(f"README.md banner skill count is {count.group(1) if count else 'missing'}, but there are {len(skills)} skills")

# --- 4. Resources never use the Claude-only variable ----------------------
for path in sorted((PLUGIN / "resources").rglob("*.md")):
    uses = read(path).count("${CLAUDE_PLUGIN_ROOT}")
    allowed = 1 if path.name == "shared-rules.md" else 0  # the note about older session files
    if uses > allowed:
        fail(f"{path.relative_to(ROOT)}: uses ${{CLAUDE_PLUGIN_ROOT}}; write <plugin-root>")

# --- 5. Codex starter prompts name real skills ----------------------------
interface = codex_plugin.get("extensions", {}).get("com.openai", {}).get("interface", {})
for prompt in interface.get("defaultPrompt", []):
    for name in re.findall(r"\$([a-z][a-z-]*)", prompt):
        if name not in skills:
            fail(f"plugins/nlyu-pm/plugin.json: starter prompt names ${name}, which is not a skill")
for key in ("composerIcon", "logo"):
    icon = interface.get(key)
    if icon and not (PLUGIN / icon).is_file():
        fail(f"plugins/nlyu-pm/plugin.json: {key} {icon!r} does not exist")

# --- 6. The published contract matches what the plugin does ---------------
contract = load(PLUGIN / "contract.json")
templates = PLUGIN / "resources" / "templates"
unattended_rules = read(PLUGIN / "resources" / "unattended.md")
C = "plugins/nlyu-pm/contract.json"

if not isinstance(contract.get("contract"), int):
    fail(f"{C}: 'contract' must be a whole number")
if contract.get("plugin_version") != claude_plugin.get("version"):
    fail(f"{C}: plugin_version is {contract.get('plugin_version')}, the plugin is {claude_plugin.get('version')}")
if sorted(contract.get("skills", [])) != skills:
    fail(f"{C}: skills do not match the skill folders")
agents = sorted(p.stem for p in (PLUGIN / "agents").glob("*.md"))
if sorted(contract.get("reviewers", [])) != agents:
    fail(f"{C}: reviewers do not match the files in agents/")

starting = contract.get("starting", {})
for key, marker in (("unattended_skills", "RESULT: blocked"), ("issue_skills", "**From an issue.**")):
    listed = set(starting.get(key, []))
    for skill in skills:
        has = marker in read(PLUGIN / "skills" / skill / "SKILL.md")
        if has != (skill in listed):
            fail(f"{C}: starting.{key} {'lists' if skill in listed else 'leaves out'} {skill}, but its SKILL.md says otherwise")
if starting.get("unattended_word") != "unattended" or str(starting.get("answers_file")) not in unattended_rules:
    fail(f"{C}: starting.unattended_word or starting.answers_file is not what unattended.md describes")

files = contract.get("files", {})
workspace_rules = read(PLUGIN / "resources" / "workspace.md")
for stage, key in (("discovery", "discovery"), ("prototype", "prototype_notes"), ("prd", "prd")):
    name = files.get(key, "")
    template = templates / name
    if not name or not template.is_file():
        fail(f"{C}: files.{key} is {name!r}, and there is no template of that name")
        continue
    row = re.search(r"^\| Status \|(.*)$", read(template), re.M)
    for word in contract.get("status", {}).get(stage, []):
        if not row or word not in row.group(1):
            fail(f"{C}: status.{stage} lists {word!r}, which is not in the Status row of templates/{name}")
    approved = contract.get("approved_by_a_pm", {}).get(stage)
    if approved not in contract.get("status", {}).get(stage, []):
        fail(f"{C}: approved_by_a_pm.{stage} is not one of status.{stage}")
for folder in contract.get("folders", {}).get("outputs", []):
    if f"{folder}/" not in workspace_rules:
        fail(f"{C}: folders.outputs lists {folder!r}, which workspace.md does not mention")

handoff = contract.get("prd_handoff", {})
prd_template = read(templates / "03-prd.md") if (templates / "03-prd.md").is_file() else ""
for row_name in handoff.get("header_rows", []):
    if f"\n| {row_name} |" not in prd_template:
        fail(f"{C}: prd_handoff.header_rows lists {row_name!r}, which is not a row of the PRD template's header")
for name, table in handoff.get("tables", {}).items():
    start = prd_template.find("\n" + table.get("under", "\0") + "\n")
    header = re.search(r"^\|.*\|$", prd_template[start:], re.M) if start >= 0 else None
    found = [c.strip() for c in header.group(0).strip("|").split("|")] if header else None
    if found != table.get("columns"):
        fail(f"{C}: prd_handoff.tables.{name} does not match the PRD template (template has {found})")

for prefix in contract.get("ids", {}).values():
    if f"`{prefix}-###`" not in shared_rules:
        fail(f"{C}: ids lists {prefix!r}, which shared-rules.md does not define as `{prefix}-###`")
for value in contract.get("unattended_result", []):
    if f"`{value}`" not in unattended_rules:
        fail(f"{C}: unattended_result lists {value!r}, which unattended.md does not")
if not (ROOT / "docs" / "CONTRACT.md").is_file() or "docs/CONTRACT.md" not in readme:
    fail("docs/CONTRACT.md: missing, or not linked from README.md")

if problems:
    print(f"{len(problems)} problem(s):")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
print(f"OK: version {versions['README.md banner']}, {len(skills)} skills ({', '.join(skills)})")
