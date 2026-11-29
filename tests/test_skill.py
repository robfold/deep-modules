from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DEEP = SKILLS / "seam-check"
SURVEY = SKILLS / "hotspot-survey"
DEEP_REFS = DEEP / "references"
SURVEY_REFS = SURVEY / "references"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKET = ROOT / ".claude-plugin" / "marketplace.json"
KO_LINE = "에이전트가 읽는 정본은 [SKILL.md](SKILL.md)다. 이 파일은 같은 내용을 사람이 읽도록 옮긴 것이다."


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    match = re.match(r"---\n(.*?)\n---\n", read(path), re.DOTALL)
    assert match, path
    return match.group(1)


def words(path):
    return len(re.findall(r"\S+", read(path)))


def headings(path, level):
    return len(re.findall(rf"(?m)^{'#' * level} ", read(path)))


def section(text, title):
    match = re.search(rf"(?ms)^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text)
    assert match, title
    return match.group(1)


class DeepModulesSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        meta = frontmatter(DEEP / "SKILL.md")
        self.assertRegex(meta, r"(?m)^name: seam-check$")
        self.assertIn("Use when", meta)
        self.assertIn("Korean triggers", meta)
        self.assertIn("use hotspot-survey", meta)
        self.assertNotIn("disable-model-invocation", meta)
        self.assertNotIn("TODO", read(DEEP / "SKILL.md"))

    def test_house_shape(self):
        text = read(DEEP / "SKILL.md")
        self.assertIn("fails in three ways:", text)
        self.assertEqual(len(re.findall(r"(?m)^- \*\*.+\.\*\* ", text.split("## Steps")[0])), 3)
        for n in range(1, 8):
            self.assertRegex(text, rf"(?m)^### {n}\. ")
        self.assertIn("## Rules that hold at every size", text)
        self.assertIn("[sources.md](references/sources.md)", text)

    def test_steps_point_to_references_and_read_back(self):
        text = read(DEEP / "SKILL.md")
        for ref in ("vocabulary.md", "checks.md", "deepening.md", "design-it-twice.md"):
            self.assertIn(f"](references/{ref})", text)
        for phrase in ("**confirmed**", "**inferred**", "**unknown**", "Read it back to the user", "Change no code until the user agrees"):
            self.assertIn(phrase, text)

    def test_rules_are_explicit(self):
        text = read(DEEP / "SKILL.md")
        for phrase in (
            "Two adapters make a seam",
            "One adapter means a hypothetical seam",
            "Tests cross the seam that callers cross",
            "Internal seams stay internal",
            "Every dependency is suspect until it is basic to the concept",
            "Never call a module shallow from its name or file size alone",
            "Describe before you refactor",
            'Do not swap in "component", "service", "API", "boundary"',
        ):
            self.assertIn(phrase, text)

    def test_vocabulary_is_exact(self):
        text = read(DEEP_REFS / "vocabulary.md")
        for term in (
            "**Module**",
            "**Interface**",
            "**Implementation**",
            "**Depth**",
            "**Seam**",
            "**Enabling point**",
            "**Adapter**",
            "**Leverage**",
            "**Locality**",
            "Michael Feathers",
            "**Object seam**",
            "**Link seam**",
            "same in production and in tests",
        ):
            self.assertIn(term, text)

    def test_checks_and_smells(self):
        text = read(DEEP_REFS / "checks.md")
        for phrase in (
            "Deletion test",
            "The interface is the test surface",
            "One adapter means a hypothetical seam",
            "Two adapters",
            "Do not measure depth as implementation lines divided by interface lines",
            "Do not refactor while you are still describing",
            "**Shotgun surgery**",
            "**Middle man**",
            "**Speculative generality**",
            "**Long test setup**",
        ):
            self.assertIn(phrase, text)

    def test_deepening_reference_covers_dependencies_and_tests(self):
        text = read(DEEP_REFS / "deepening.md")
        for phrase in (
            "In-process",
            "Local stand-in",
            "Remote but owned",
            "Third party",
            "Name the enabling point",
            "Merge first, then extract",
            "Replace tests; do not layer them",
            "Prove each new test can fail",
            "Delete an old test only when a proven new test covers its behaviour",
        ):
            self.assertIn(phrase, text)

    def test_design_it_twice_compares_without_implementing(self):
        text = read(DEEP_REFS / "design-it-twice.md")
        for phrase in (
            "at least three designs",
            "not a proposal",
            "**depth**",
            "**locality**",
            "**seam placement**",
            "tell the user before you start because it costs more",
            "Do not implement any design until the user chooses",
        ):
            self.assertIn(phrase, text)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(DEEP / "agents" / "openai.yaml")
        self.assertIn('display_name: "Seam Check"', text)
        self.assertIn("$seam-check", text)

    def test_skill_stays_small(self):
        self.assertLessEqual(words(DEEP / "SKILL.md"), 900)


class ArchitectureSurveySkillTest(unittest.TestCase):
    def test_frontmatter_is_user_invoked(self):
        meta = frontmatter(SURVEY / "SKILL.md")
        self.assertRegex(meta, r"(?m)^name: hotspot-survey$")
        self.assertIn("Use when", meta)
        self.assertRegex(meta, r"(?m)^disable-model-invocation: true$")
        self.assertIn("Korean triggers", meta)
        self.assertIn("use seam-check", meta)
        self.assertNotIn("TODO", read(SURVEY / "SKILL.md"))

    def test_house_shape(self):
        text = read(SURVEY / "SKILL.md")
        self.assertIn("fails in three ways:", text)
        self.assertEqual(len(re.findall(r"(?m)^- \*\*.+\.\*\* ", text.split("## Steps")[0])), 3)
        for n in range(1, 8):
            self.assertRegex(text, rf"(?m)^### {n}\. ")
        self.assertIn("## Rules that hold at every size", text)
        self.assertIn("[sources.md](references/sources.md)", text)

    def test_workflow_is_explicit(self):
        text = read(SURVEY / "SKILL.md")
        for phrase in (
            "Load the `seam-check` skill",
            "**change frequency**",
            "**change coupling**",
            "**surprise**",
            "Run the deletion test on every suspect",
            "never into the repository",
            "Do not propose interfaces before the answer",
            "](references/hotspots.md)",
            "](references/html-report.md)",
            "](references/decision-walk.md)",
        ):
            self.assertIn(phrase, text)

    def test_strength_follows_evidence(self):
        text = read(SURVEY / "SKILL.md")
        for phrase in ("**Strong**", "**Worth exploring**", "**Speculative**", "Do not pad it"):
            self.assertIn(phrase, text)

    def test_rules_are_explicit(self):
        text = read(SURVEY / "SKILL.md")
        for phrase in (
            "Change picks the area; the deletion test picks the candidate",
            "Surprise is the signal",
            "Copies that change together are a candidate",
            "Tests are code",
            "Hotspots improve; they do not judge",
            "Three strong candidates beat twelve weak ones",
            "Nothing lands in the repository without consent",
            "The report loads nothing from outside",
        ):
            self.assertIn(phrase, text)

    def test_hotspots_reference_is_runnable(self):
        text = read(SURVEY_REFS / "hotspots.md")
        self.assertIn("git log --format=format: --name-only", text)
        for phrase in ("**hotspot**", "**X-ray**", "**trend**", "**surprise**", "at least 20 commits", "at least half"):
            self.assertIn(phrase, text)
        code = re.search(r"```python\n(.*?)```", text, re.DOTALL).group(1)
        compile(code, "hotspots.md", "exec")

    def test_decision_walk_asks_one_question(self):
        text = read(SURVEY_REFS / "decision-walk.md")
        for phrase in (
            "Ask one question per round",
            "Ask prerequisite decisions first",
            "Look up every fact in the code yourself",
            "Recommend an option only when you have evidence",
            "Write it only when the user agrees",
            "without consent",
        ):
            self.assertIn(phrase, text)

    def test_glossary_and_records_are_optional(self):
        text = read(SURVEY / "SKILL.md")
        self.assertIn("`GLOSSARY.md`", text)
        self.assertIn("`docs/adr/`", text)
        self.assertIn("Both are optional", text)

    def test_report_is_offline_and_outside_the_repo(self):
        text = read(SURVEY_REFS / "html-report.md")
        for phrase in (
            "no CDN, no external scripts",
            "$TMPDIR",
            "Never write the report into the repository",
            "confirmed facts, inferences, unknowns",
            "No `src` or `href` points outside the file",
            "**History**",
        ):
            self.assertIn(phrase, text)
        scaffold = re.search(r"```html\n(.*?)```", text, re.DOTALL).group(1)
        self.assertNotRegex(scaffold, r"(src|href)=\"https?://")
        self.assertNotIn("<script", scaffold)

    def test_ui_metadata_blocks_implicit_invocation(self):
        text = read(SURVEY / "agents" / "openai.yaml")
        self.assertIn('display_name: "Hotspot Survey"', text)
        self.assertIn("$hotspot-survey", text)
        self.assertIn("allow_implicit_invocation: false", text)

    def test_skill_stays_small(self):
        self.assertLessEqual(words(SURVEY / "SKILL.md"), 900)


class KoreanParityTest(unittest.TestCase):
    def test_skill_ko_mirrors_skill(self):
        for skill, title in ((DEEP, "Seam Check"), (SURVEY, "Hotspot Survey")):
            ko = skill / "SKILL.ko.md"
            self.assertTrue(ko.is_file(), ko)
            text = read(ko)
            self.assertFalse(text.startswith("---"), ko)
            self.assertTrue(text.startswith(f"# {title} (한국어)\n"), ko)
            self.assertIn(KO_LINE, text)
            for level in (2, 3):
                self.assertEqual(headings(skill / "SKILL.md", level), headings(ko, level), (ko, level))

    def test_sources_ko_mirrors_sources(self):
        for refs in (DEEP_REFS, SURVEY_REFS):
            en, ko = refs / "sources.md", refs / "sources.ko.md"
            self.assertTrue(ko.is_file(), ko)
            for level in (2, 3):
                self.assertEqual(headings(en, level), headings(ko, level), (ko, level))


class SourcesTest(unittest.TestCase):
    def test_deep_modules_sources(self):
        text = read(DEEP_REFS / "sources.md")
        for title in ("Practice", "Reading", "Upstream", "Related skills"):
            self.assertIn(f"## {title}", text)
        reading = section(text, "Reading")
        for book in ("Working Effectively with Legacy Code", "Refactoring", "Domain-Driven Design"):
            self.assertIn(book, reading)
        self.assertIn("the authors do not make that claim", reading)
        upstream = section(text, "Upstream")
        self.assertIn("mattpocock/skills", upstream)
        self.assertIn("codebase-design", upstream)
        self.assertIn("Ousterhout", upstream)

    def test_survey_sources(self):
        text = read(SURVEY_REFS / "sources.md")
        for title in ("Practice", "Reading", "Upstream", "Related skills"):
            self.assertIn(f"## {title}", text)
        reading = section(text, "Reading")
        self.assertIn("Software Design X-Rays", reading)
        self.assertIn("the author does not make that claim", reading)
        upstream = section(text, "Upstream")
        self.assertIn("mattpocock/skills", upstream)
        self.assertIn("improve-codebase-architecture", upstream)

    def test_relative_links_resolve(self):
        files = [p for skill in (DEEP, SURVEY) for p in [skill / "SKILL.md", skill / "SKILL.ko.md", *sorted((skill / "references").glob("*.md"))]]
        files += [README, README_KO]
        for path in files:
            for target in re.findall(r"\]\(([^)]+)\)", read(path)):
                if re.match(r"[a-z]+://", target) or target.startswith("#"):
                    continue
                resolved = (path.parent / target.split("#")[0]).resolve()
                self.assertTrue(resolved.exists(), f"{path.relative_to(ROOT)} -> {target}")


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, ROOT / ".gitignore", PLUGIN, MARKET):
            self.assertTrue(path.is_file(), path)

    def test_plugin_manifests(self):
        plugin = json.loads(read(PLUGIN))
        self.assertEqual(plugin["name"], "seam-sense")
        self.assertEqual(plugin["version"], "0.3.0")
        self.assertEqual(plugin["author"]["name"], "Rob")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["repository"], "https://github.com/robfold/seam-sense")
        market = json.loads(read(MARKET))
        self.assertEqual(market["name"], "seam-sense")
        self.assertEqual(market["plugins"][0]["name"], "seam-sense")
        self.assertEqual(market["plugins"][0]["source"], "./")

    def test_readmes_share_the_promise_and_install_path(self):
        english = read(README)
        korean = read(README_KO)
        self.assertIn("with evidence for every verdict", english)
        self.assertIn("판정마다 근거를 붙입니다", korean)
        for text in (english, korean):
            self.assertIn("/plugin marketplace add robfold/seam-sense", text)
            self.assertIn("/plugin install seam-sense@seam-sense", text)
            self.assertIn("npx skills add robfold/seam-sense", text)
            self.assertIn("skills/seam-check/", text)
            self.assertIn("skills/hotspot-survey/", text)
            self.assertIn("SKILL.ko.md", text)
            self.assertIn("/hotspot-survey", text)

    def test_sources_are_attributed(self):
        for text in (read(README), read(README_KO)):
            for phrase in (
                "mattpocock/skills",
                "Matt Pocock",
                "Michael Feathers",
                "Martin Fowler",
                "Eric Evans",
                "Adam Tornhill",
            ):
                self.assertIn(phrase, text)

    def test_license_is_mit_and_credits_both_authors(self):
        text = read(LICENSE)
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private_lanes = ("Medi" + "builder", "Capi" + "tome")
        forbidden = re.compile(
            "/"
            + r"Users/|[A-Za-z0-9._%+-]+@(gmail|naver|daum)\.com|"
            + "|".join(private_lanes),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


class OldNamesTest(unittest.TestCase):
    OLD = ("deep-modules", "architecture-survey")

    def test_old_names_are_not_used_as_names_outside_upstream(self):
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or ".git" in path.parts or "tests" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            text = re.sub(r"(?ms)^## Upstream\n.*?(?=^## |\Z)", "", text)
            for old in self.OLD:
                for pattern in ("$" + old, "skills/" + old, "robfold/" + old, "robfold.dev/" + old):
                    self.assertIsNone(re.search(re.escape(pattern) + r"(?![\w-])", text), f"{path.relative_to(ROOT)}: {pattern}")
                self.assertIsNone(re.search(r"(?m)^name: " + re.escape(old) + "$", text), f"{path.relative_to(ROOT)}: name: {old}")


if __name__ == "__main__":
    unittest.main()
