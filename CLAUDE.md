# CLAUDE.md

Guidance for Claude Code when working in this repository.

## First Run: Installation

On first use, ask the user where to install the skills and agents:

> "Where should I install codie-sanchez-skills?
> - **Project** (default) — `.claude/` in the current project folder. Only available in this project.
> - **User** — `~/.claude/` in your home directory. Available in all projects.
>
> Press Enter to use the default (project)."

Installation copies `skills/`, `agents/` and `references/` into the chosen `.claude/` directory. Skills load shared files from `<plugin_root>` (two levels above the skill's base path), so `references/` must sit beside `skills/`:

```bash
# Project (default)
cp -r skills/ agents/ references/ .claude/

# User (global)
cp -r skills/ agents/ references/ ~/.claude/
```

Restart Claude Code after installing so the new skills and agents load. As a plugin, the manifests are `.claude-plugin/plugin.json` + `marketplace.json` (Claude Code) and `.codex-plugin/plugin.json` (Codex).

---

## What This Is

An unofficial skill library for buying "boring", cash-flowing small businesses, inspired by Codie Sanchez's publicly available teaching. Content only, no build. It is not affiliated with or endorsed by her or her companies; skills never speak as her and never use her branding.

## Architecture

- **Skills** (`skills/<name>/SKILL.md`): standalone, user-invocable, frontmatter `name` + `description`. Each method skill writes one UPPERCASE file in `output/` and starts with the shared **Evidence & Authority Preflight** block (identical text in every method skill; `codie-orchestrator` does not carry it).
- **Agents** (`agents/<name>.md`): `codie-orchestrator` (entry point) and five internal stage subagents. Frontmatter: `name`, `description`, `tools`, `model`.
- **References** (`references/`): `key-points.md` (the method in our own words, with source URLs), `evidence-and-advice.md` (labels, unknowns, not-advice note), `orchestration.md` (stages A–E, pipeline, brief format, DEAL_SUMMARY sections).

### Pipeline

```
sub-search → sub-evaluate → sub-deal → sub-diligence → sub-operate
```

Diligence findings that change the numbers loop back to valuation, structure and negotiation. `sub-operate`'s two skills are independent.

### Output

Everything generated goes to `output/` (ships with `.gitkeep` only). The orchestrator writes `output/DEAL_SUMMARY.md` for stages A–D.

## Rules for editing

- **Copyright:** paraphrase methods in your own words. Never paste text from *Main Street Millionaire* or other copyrighted material. Mark standard industry practice as **[general practice]** in `references/key-points.md`.
- **Paths:** skills and agents reference packaged files as `<plugin_root>/...`, never relative to the working directory.
- **Advice boundary:** valuation, financing, LOI, negotiation, diligence and contrarian-check skills end their output with the exact not-advice note from `references/evidence-and-advice.md`. Unknown numbers stay `unknown`.

## Adding a Skill

1. Create `skills/<name>/SKILL.md` with frontmatter `name` (same as folder) and a `description` that contains "Use when" and names its UPPERCASE output file.
2. Paste the shared preflight block directly under the `# ` title (copy it from any `cs-*` skill unchanged).
3. Add it to the skills table in `README.md`, to a subagent's skill list and write set, and to `references/orchestration.md`.

## Adding a Subagent

1. Create `agents/sub-<name>.md` with `name`, `description` (starting "Internal subagent. Called by codie-orchestrator only."), `tools`, `model`.
2. List the skill paths it loads and its write set; wire it into `references/orchestration.md` and the orchestrator.
3. Add it to the agents table in `README.md`.

## Tests

```bash
python -m unittest discover -s tests -v
```

Checks every skill's frontmatter, README listing, the shared preflight, output-file names, the not-advice note, agent frontmatter and skill references, and manifest JSON.
