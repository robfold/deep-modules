from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DEEP = SKILLS / "deep-modules"
SURVEY = SKILLS / "architecture-survey"
DEEP_SKILL = DEEP / "SKILL.md"
DEEPENING = DEEP / "references" / "deepening.md"
TWICE = DEEP / "references" / "design-it-twice.md"
SURVEY_SKILL = SURVEY / "SKILL.md"
REPORT = SURVEY / "references" / "html-report.md"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    match = re.match(r"---\n(.*?)\n---\n", read(path), re.DOTALL)
    assert match, path
    return match.group(1)


class DeepModulesSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        meta = frontmatter(DEEP_SKILL)
        self.assertRegex(meta, r"(?m)^name: deep-modules$")
        self.assertRegex(meta, r"(?m)^description: Use when .+")
        self.assertIn("Korean triggers", meta)
        self.assertNotIn("disable-model-invocation", meta)
        self.assertNotIn("TODO", read(DEEP_SKILL))

    def test_vocabulary_is_exact(self):
        text = read(DEEP_SKILL)
        for term in (
            "**Module**",
            "**Interface**",
            "**Implementation**",
            "**Depth**",
            "**Seam**",
            "**Adapter**",
            "**Leverage**",
            "**Locality**",
            "Michael Feathers",
        ):
            self.assertIn(term, text)
        self.assertIn('Do not swap in "component", "service", "API", "boundary"', text)

    def test_checks_are_explicit(self):
        text = read(DEEP_SKILL)
        for phrase in (
            "Deletion test",
            "The interface is the test surface",
            "One adapter means a hypothetical seam",
            "Two adapters",
            "Internal seams are allowed",
        ):
            self.assertIn(phrase, text)

    def test_evidence_is_separated_and_not_invented(self):
        text = read(DEEP_SKILL)
        for phrase in (
            "confirmed fact",
            "inference",
            "unknown",
            "Never call a module shallow from its name or file size alone",
        ):
            self.assertIn(phrase, text)

    def test_rejected_framings_are_named(self):
        text = read(DEEP_SKILL)
        self.assertIn("Do not measure depth as implementation lines divided by interface lines", text)
        self.assertIn("Do not refactor while you are still describing", text)

    def test_deepening_reference_covers_dependencies_and_tests(self):
        text = read(DEEPENING)
        for phrase in (
            "In-process",
            "Local stand-in",
            "Remote but owned",
            "Third party",
            "Replace tests; do not layer them",
            "Prove each new test can fail",
            "Delete an old test only when a proven new test covers its behaviour",
        ):
            self.assertIn(phrase, text)

    def test_design_it_twice_compares_without_implementing(self):
        text = read(TWICE)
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
        self.assertIn('display_name: "Deep Modules"', text)
        self.assertIn("$deep-modules", text)

    def test_skill_stays_small(self):
        self.assertLessEqual(len(re.findall(r"\S+", read(DEEP_SKILL))), 700)


class ArchitectureSurveySkillTest(unittest.TestCase):
    def test_frontmatter_is_user_invoked(self):
        meta = frontmatter(SURVEY_SKILL)
        self.assertRegex(meta, r"(?m)^name: architecture-survey$")
        self.assertRegex(meta, r"(?m)^description: Use when .+")
        self.assertRegex(meta, r"(?m)^disable-model-invocation: true$")
        self.assertIn("Korean triggers", meta)
        self.assertNotIn("TODO", read(SURVEY_SKILL))

    def test_workflow_is_explicit(self):
        text = read(SURVEY_SKILL)
        for phrase in (
            "Scope → Explore → Test → Report → Pick → Walk",
            "git log --oneline",
            "Run the deletion test on every suspect",
            "never into the repository",
            "Do not propose interfaces before the answer",
            "Load the `deep-modules` skill",
        ):
            self.assertIn(phrase, text)

    def test_strength_follows_evidence(self):
        text = read(SURVEY_SKILL)
        for phrase in ("**Strong**", "**Worth exploring**", "**Speculative**", "Do not pad it"):
            self.assertIn(phrase, text)

    def test_decision_walk_asks_one_question(self):
        text = read(SURVEY_SKILL)
        for phrase in (
            "Ask one question per round",
            "prerequisite decisions first",
            "Look up every fact in the code yourself",
            "Recommend an option only when you have evidence",
        ):
            self.assertIn(phrase, text)

    def test_glossary_and_records_are_optional_and_consented(self):
        text = read(SURVEY_SKILL)
        self.assertIn("`GLOSSARY.md`", text)
        self.assertIn("`docs/adr/`", text)
        self.assertIn("Both are optional", text)
        self.assertIn("Write it only when the user agrees", text)
        self.assertIn("without consent", text)

    def test_report_is_offline_and_outside_the_repo(self):
        text = read(REPORT)
        for phrase in (
            "no CDN, no external scripts",
            "$TMPDIR",
            "Never write the report into the repository",
            "confirmed facts, inferences, unknowns",
            "No `src` or `href` points outside the file",
        ):
            self.assertIn(phrase, text)
        scaffold = re.search(r"```html\n(.*?)```", text, re.DOTALL).group(1)
        self.assertNotRegex(scaffold, r"(src|href)=\"https?://")
        self.assertNotIn("<script", scaffold)

    def test_ui_metadata_blocks_implicit_invocation(self):
        text = read(SURVEY / "agents" / "openai.yaml")
        self.assertIn('display_name: "Architecture Survey"', text)
        self.assertIn("$architecture-survey", text)
        self.assertIn("allow_implicit_invocation: false", text)

    def test_skill_stays_small(self):
        self.assertLessEqual(len(re.findall(r"\S+", read(SURVEY_SKILL))), 700)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, ROOT / ".gitignore"):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_path(self):
        english = read(README)
        korean = read(README_KO)
        self.assertIn("with evidence for every verdict", english)
        self.assertIn("모든 판정에 근거를 붙입니다", korean)
        for text in (english, korean):
            self.assertIn("npx skills add robfold/deep-modules", text)
            self.assertIn("https://github.com/robfold/deep-modules.git", text)
            self.assertIn("skills/deep-modules", text)
            self.assertIn("skills/architecture-survey", text)
            self.assertIn("$architecture-survey", text)
            self.assertIn("$deep-modules", text)

    def test_sources_are_attributed(self):
        for text in (read(README), read(README_KO)):
            for phrase in (
                "mattpocock/skills",
                "Matt Pocock",
                "John Ousterhout",
                "A Philosophy of Software Design",
                "Michael Feathers",
                "Alistair Cockburn",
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


if __name__ == "__main__":
    unittest.main()
