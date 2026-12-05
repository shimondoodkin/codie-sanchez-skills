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

An unofficial skill library based on the twelve P's of Codie Sanchez's book *Own or Be Owned* (2026): build a business that runs without its owner. Content only, no build. It is not affiliated with or endorsed by the author; skills never speak as her, never reproduce book text and never point to her paid programmes.

## Architecture

- **Skills** (`skills/<name>/SKILL.md`): standalone, user-invocable, frontmatter `name` + `description`. `cs-owner-score` plus one skill per P (`cs-pricing`, `cs-persona`, `cs-problem`, `cs-product`, `cs-profit`, `cs-pitch`, `cs-people`, `cs-promote`, `cs-process`, `cs-predicament`, `cs-path`, `cs-protect`). Each method skill writes one UPPERCASE file in `output/`, starts with the shared **Evidence & Authority Preflight** block (identical text; `codie-orchestrator` does not carry it) and ends with a signed commitment and a team handoff.
- **Review loop**: `cs-review` evaluates the checks in `references/checklist.md` (benchmarks, data catalog D01–D42, checks per P) for one P, several, all or those due, reports missing data and keeps a ledger in `output/ledger/` (check results, watchlist, metrics history, review log) so cyclic runs remember open issues and re-request missing data.
- **Agents** (`agents/<name>.md`): `codie-orchestrator` (entry point; runs `cs-owner-score` and `cs-review` itself) and four internal phase subagents. Frontmatter: `name`, `description`, `tools`, `model`.
- **References** (`references/`): `key-points.md` (the book's method in our own words), `evidence-and-advice.md` (labels, unknowns, not-advice note), `orchestration.md` (P table, dependency order, routes, ledger, brief format, OWNER_PLAN sections), `checklist.md` (data catalog and checks).

### Pipeline

```
cs-owner-score → sub-orient (Persona → Problem → Product → Pricing)
              → sub-money (Profit → Pitch) → sub-machine (People → Promote → Process)
              → sub-net (Predicament → Path → Protect)
```

The book's loop is score → fix the two weakest P's for 90 days → rescore; the orchestrator runs only what those two P's need.

### Output

Everything generated goes to `output/` (ships with `.gitkeep` only). The orchestrator writes `output/OWNER_SCORE.md` and `output/OWNER_PLAN.md`; `cs-review` writes `output/REVIEW.md`, `output/DATA_REQUEST.md` and `output/ledger/`.

## Rules for editing

- **Copyright:** paraphrase the book's methods in your own words. Framework names are fine as labels; never paste passages, worksheets or scripts from the book.
- **Paths:** skills and agents reference packaged files as `<plugin_root>/...`, never relative to the working directory.
- **Checklist:** every check names existing data IDs and a cadence (W/M/Q); every data item is used by a check; the template in `skills/cs-review/references/` lists exactly the catalog's IDs. Tests enforce this — regenerate the template when the catalog changes.
- **Advice boundary:** `cs-profit`, `cs-people`, `cs-path`, `cs-protect` and `cs-review` end their output with the exact not-advice note from `references/evidence-and-advice.md`. Unknown numbers stay `unknown`; customer words are real or placeholders.

## Adding a Skill

1. Create `skills/<name>/SKILL.md` with frontmatter `name` (same as folder) and a `description` that contains "Use when" and ends "outputs NAME.md."
2. Paste the shared preflight block directly under the `# ` title (copy it unchanged from any `cs-*` skill).
3. Add it to the README skills table, to one subagent's skill list and write set, and to `references/orchestration.md`.

## Adding a Subagent

1. Create `agents/sub-<name>.md` with `name`, `description` (starting "Internal subagent. Called by codie-orchestrator only."), `tools`, `model`.
2. List the skill paths it loads and its write set; wire it into `references/orchestration.md` and the orchestrator.
3. Add it to the README agents table.

## Tests

```bash
python -m unittest discover -s tests -v
```

Checks every skill's frontmatter, README listing, the shared preflight, output-file names, the not-advice note, agent frontmatter, one-owner-per-skill, packaged paths and manifest JSON.
