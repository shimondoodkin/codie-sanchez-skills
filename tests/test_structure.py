"""Structure checks: skill and agent frontmatter, README listing, shared preflight, manifests."""
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILLS = sorted(p.parent.name for p in (REPO / "skills").glob("*/SKILL.md"))
AGENTS = sorted(p.stem for p in (REPO / "agents").glob("*.md"))
ENTRY = "codie-orchestrator"
METHOD_SKILLS = [s for s in SKILLS if s != ENTRY]
PRE = "## Evidence & Authority Preflight"
NOT_ADVICE = ("> **Not financial, legal or tax advice.** This is an educational draft based on the information "
              "supplied. Check numbers, contracts, employment and tax decisions with a qualified accountant, "
              "attorney or adviser before you act.")
ADVICE_SKILLS = ["cs-profit", "cs-people", "cs-path", "cs-protect", "cs-review"]
P_SKILLS = ["cs-pricing", "cs-persona", "cs-problem", "cs-product", "cs-profit", "cs-pitch", "cs-people",
            "cs-promote", "cs-process", "cs-predicament", "cs-path", "cs-protect"]
SCORED_BY_ORCHESTRATOR = ["cs-owner-score", "cs-review"]


def read(rel):
    return (REPO / rel).read_text(encoding="utf-8")


def frontmatter(text):
    """Parse a simple `key: value` YAML frontmatter block; return (fields, body)."""
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return {}, text
    fields = {}
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep or not re.fullmatch(r"[a-z_-]+", key):
            raise ValueError(f"bad frontmatter line: {line!r}")
        fields[key] = value.strip()
    return fields, m.group(2)


def output_file(skill):
    """The UPPERCASE output file named at the end of a skill's description, or None."""
    fm, _ = frontmatter(read(f"skills/{skill}/SKILL.md"))
    m = re.search(r"outputs ([A-Z0-9_]+\.md)\.$", fm.get("description", ""))
    return m.group(1) if m else None


def preflight(text):
    m = re.search(rf"^{re.escape(PRE)}\n.*?(?=^## )", text, re.S | re.M)
    return m.group(0) if m else None


class TestSkills(unittest.TestCase):
    def test_inventory(self):
        self.assertIn(ENTRY, SKILLS)
        self.assertEqual(sorted(METHOD_SKILLS), sorted(P_SKILLS + SCORED_BY_ORCHESTRATOR))

    def test_frontmatter_valid(self):
        for s in SKILLS:
            with self.subTest(skill=s):
                fm, body = frontmatter(read(f"skills/{s}/SKILL.md"))
                self.assertTrue(fm, "missing frontmatter")
                self.assertEqual(set(fm), {"name", "description"})
                self.assertEqual(fm["name"], s, "name must match folder")
                self.assertRegex(s, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertIn("Use when", fm["description"])
                self.assertLessEqual(len(fm["description"]), 1024)
                self.assertTrue(body.lstrip().startswith("# "), "body starts with a title")

    def test_method_skills_name_uppercase_output(self):
        for s in METHOD_SKILLS:
            with self.subTest(skill=s):
                out = output_file(s)
                self.assertIsNotNone(out, "description must end 'outputs NAME.md.'")
                self.assertIn(f"`output/{out}`", read(f"skills/{s}/SKILL.md"), "Output Format must name the file")

    def test_output_files_unique(self):
        outs = [output_file(s) for s in METHOD_SKILLS]
        self.assertNotIn(None, outs)
        self.assertEqual(len(outs), len(set(outs)))

    def test_shared_preflight_identical_and_under_title(self):
        blocks = set()
        for s in METHOD_SKILLS:
            with self.subTest(skill=s):
                text = read(f"skills/{s}/SKILL.md")
                self.assertEqual(text.count(PRE), 1)
                lines = [l for l in frontmatter(text)[1].splitlines() if l.strip()]
                self.assertTrue(lines[0].startswith("# "))
                self.assertEqual(lines[1], PRE)
                blocks.add(preflight(text))
        self.assertEqual(len(blocks), 1, "preflight text must be identical in every method skill")
        self.assertNotIn(PRE, read(f"skills/{ENTRY}/SKILL.md"))

    def test_advice_skills_carry_not_advice_note(self):
        self.assertIn(NOT_ADVICE, read("references/evidence-and-advice.md"))
        for s in ADVICE_SKILLS:
            with self.subTest(skill=s):
                self.assertIn(NOT_ADVICE, read(f"skills/{s}/SKILL.md"))

    def test_no_cwd_relative_reference_paths(self):
        for p in list((REPO / "skills").glob("*/SKILL.md")) + list((REPO / "agents").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            m = re.search(r"`(?:references|skills|agents)/[\w<]", text)
            if m:
                self.fail(f"{p.name}: use <plugin_root>/ for packaged paths near {text[m.start():m.start()+40]!r}")
            for ref in re.findall(r"<plugin_root>/([\w./-]+\.md)", text):
                if "<name>" in ref:
                    continue
                self.assertTrue((REPO / ref).exists(), f"{p.name} references missing {ref}")


class TestChecklist(unittest.TestCase):
    PREFIX = {"Pricing": "PRC", "Persona": "PER", "Problem": "PRB", "Product": "PRD", "Profit": "PFT",
              "Pitch": "PIT", "People": "PPL", "Promote": "PRM", "Process": "PRO", "Predicament": "PRE",
              "Path": "PTH", "Protect": "PRT"}

    def setUp(self):
        self.text = read("references/checklist.md")
        self.data = dict(re.findall(r"^\| (D\d\d) \| .+? \| .+? \| ([WMQ]) \|$", self.text, re.M))
        self.checks = re.findall(r"^\| ([A-Z]{3}-\d) \| .+? \| .+? \| ((?:D\d\d(?:, )?)+) \| ([WMQ]) \|$", self.text, re.M)

    def test_catalog_ids_unique_and_sequential(self):
        ids = re.findall(r"^\| (D\d\d) \|", self.text, re.M)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(ids, [f"D{i:02d}" for i in range(1, len(ids) + 1)])

    def test_every_p_has_a_section_with_checks(self):
        for p, prefix in self.PREFIX.items():
            with self.subTest(p=p):
                self.assertIn(f"### {p}\n", self.text)
                self.assertGreaterEqual(sum(1 for c in self.checks if c[0].startswith(prefix + "-")), 2)

    def test_check_rows_parse_and_reference_known_data(self):
        rows = re.findall(r"^\| ([A-Z]{3}-\d) \|", self.text, re.M)
        self.assertEqual(len(rows), len(self.checks), "a check row did not parse (data IDs or cadence malformed)")
        self.assertEqual(len(rows), len(set(rows)))
        used = set()
        for cid, data, _ in self.checks:
            for d in re.findall(r"D\d\d", data):
                self.assertIn(d, self.data, f"{cid} uses unknown {d}")
                used.add(d)
        self.assertEqual(used, set(self.data), "every data item must be used by at least one check")

    def test_template_matches_catalog(self):
        tmpl = read("skills/cs-review/references/data-sheet-template.md")
        self.assertEqual(re.findall(r"^\| (D\d\d) \|", tmpl, re.M), sorted(self.data))


class TestReadme(unittest.TestCase):
    def test_every_skill_and_agent_listed(self):
        readme = read("README.md")
        for s in SKILLS:
            self.assertIn(f"| `{s}` |", readme, f"skill {s} missing from README skills table")
        for a in AGENTS:
            self.assertIn(f"| `{a}` |", readme, f"agent {a} missing from README agents table")

    def test_unofficial_and_not_advice_notices(self):
        readme = read("README.md")
        self.assertIn("Unofficial", readme)
        self.assertIn("Not financial, legal or tax advice", readme)


class TestAgents(unittest.TestCase):
    def test_agent_frontmatter(self):
        self.assertIn(ENTRY, AGENTS)
        subs = [a for a in AGENTS if a.startswith("sub-")]
        self.assertTrue(4 <= len(subs) <= 6, subs)
        for a in AGENTS:
            with self.subTest(agent=a):
                fm, _ = frontmatter(read(f"agents/{a}.md"))
                self.assertTrue(fm)
                for key in ("name", "description", "tools", "model"):
                    self.assertTrue(fm.get(key), f"missing {key}")
                self.assertEqual(fm["name"], a)
                if a.startswith("sub-"):
                    self.assertTrue(fm["description"].startswith(
                        "Internal subagent. Called by codie-orchestrator only."))

    def test_every_method_skill_owned_by_exactly_one_subagent(self):
        owners = {s: [] for s in P_SKILLS}
        for a in AGENTS:
            if not a.startswith("sub-"):
                continue
            for s in re.findall(r"<plugin_root>/skills/([\w-]+)/SKILL\.md", read(f"agents/{a}.md")):
                owners.setdefault(s, []).append(a)
        for s, who in owners.items():
            self.assertEqual(len(who), 1, f"{s} owned by {who}")
        orchestrator = read(f"skills/{ENTRY}/SKILL.md")
        for s in SCORED_BY_ORCHESTRATOR:
            self.assertIn(f"<plugin_root>/skills/{s}/SKILL.md", orchestrator)

    def test_every_method_skill_ends_with_commitment_and_handoff(self):
        for s in P_SKILLS:
            with self.subTest(skill=s):
                text = read(f"skills/{s}/SKILL.md")
                self.assertIn("## Commitment (owner signs)", text)
                self.assertIn("## Team Handoff", text)


class TestManifests(unittest.TestCase):
    def test_manifests_parse_and_agree(self):
        names, versions = set(), set()
        for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
                    ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json"):
            data = json.loads(read(rel))
            names.add(data["name"])
            if "version" in data:
                versions.add(data["version"])
        self.assertEqual(names, {"codie-sanchez-skills"})
        self.assertEqual(len(versions), 1)

    def test_license_is_mit(self):
        self.assertTrue(read("LICENSE").startswith("MIT License"))


if __name__ == "__main__":
    unittest.main()
