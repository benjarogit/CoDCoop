import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import importlib.util

_spec = importlib.util.spec_from_file_location(
    "check_repo_hygiene",
    Path(__file__).resolve().parents[1] / "tools/check-repo-hygiene.py",
)
hygiene = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hygiene)


class ChangelogVersions(unittest.TestCase):
    def test_matching_dated_heading_passes(self):
        text = "# Changelog\n\n## 0.6.4 \u00b7 2026-11-30\n\n- entry\n\n## 0.6.3 \u00b7 2026-11-20\n"
        self.assertEqual(hygiene.version_issues(text, "0.6.4"), [])

    def test_unreleased_heading_of_current_version_fails(self):
        text = "## 0.6.4 \u00b7 Unreleased / In Entwicklung\n"
        issues = hygiene.version_issues(text, "0.6.4")
        self.assertTrue(any("unreleased" in issue for issue in issues), issues)

    def test_older_version_than_suite_fails(self):
        text = "## 0.6.3 \u00b7 2026-11-20\n"
        issues = hygiene.version_issues(text, "0.6.4")
        self.assertTrue(any("newest version is 0.6.3" in issue for issue in issues), issues)

    def test_in_entwicklung_heading_fails(self):
        text = "## 0.6.4 \u00b7 In Entwicklung\n"
        self.assertTrue(hygiene.version_issues(text, "0.6.4"))


class Duplicates(unittest.TestCase):
    def test_identical_files_are_reported_once_per_group(self):
        groups = hygiene.duplicate_paths({"a.txt": b"x", "b.txt": b"x", "c.txt": b"y"})
        self.assertEqual(groups, [["a.txt", "b.txt"]])

    def test_license_pair_identical_by_design_is_allowed(self):
        names = sorted(set().union(*hygiene.ALLOWED_DUPLICATES))
        contents = {name: b"same licence text" for name in names}
        self.assertEqual(hygiene.duplicate_paths(contents), [])

    def test_different_content_is_not_a_duplicate(self):
        self.assertEqual(hygiene.duplicate_paths({"a.txt": b"x", "b.txt": b"y"}), [])


class Leftovers(unittest.TestCase):
    def test_editor_leftovers_are_found(self):
        found = hygiene.leftover_paths(
            ["src/ok.cpp", "src/old.cpp.bak", "docs/note~", "sub/.DS_Store"]
        )
        self.assertEqual(found, ["docs/note~", "src/old.cpp.bak", "sub/.DS_Store"])

    def test_regular_files_are_ignored(self):
        self.assertEqual(hygiene.leftover_paths(["src/main.cpp", "third_party/gui/PyInstaller-COPYING.txt"]), [])


class GuidePairs(unittest.TestCase):
    def test_missing_german_counterpart_is_reported(self):
        issues = hygiene.pair_issues(["docs/setup.md", "docs/connect.md", "docs/connect.de.md"], ["setup", "connect"])
        self.assertEqual(issues, ["missing guide docs/setup.de.md"])

    def test_complete_pairs_pass(self):
        paths = ["docs/setup.md", "docs/setup.de.md", "docs/connect.md", "docs/connect.de.md"]
        self.assertEqual(hygiene.pair_issues(paths, ["setup", "connect"]), [])

    def test_topics_are_read_from_the_site_builder(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "tools").mkdir()
            (root / "tools/build-project-site.py").write_text(
                "GUIDES = {\n"
                '    "setup": ("", "Installation", "Installation"),\n'
                '    "linux": ("linux/", "Linux", "Linux"),\n'
                "}\n"
            )
            self.assertEqual(hygiene.guide_topics(root), ["linux", "setup"])


class Links(unittest.TestCase):
    def test_local_and_anchor_links_are_ignored(self):
        text = "[a](https://example.org/x) [b](#anchor) [c](mailto:dev@example.org)"
        self.assertEqual(hygiene.link_targets(text), [])

    def test_relative_links_are_collected(self):
        self.assertEqual(hygiene.link_targets("[a](docs/setup.md) [b](<docs/connect.md>)"), ["docs/setup.md", "docs/connect.md"])

    def test_broken_link_is_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/guide.md").write_text("x")
            errors, warnings = hygiene.link_issues(root, "docs/guide.md", "[ok](guide.md) [bad](missing.md)")
            self.assertEqual(errors, ["docs/guide.md: broken link missing.md"])
            self.assertEqual(warnings, [])

    def test_missing_evidence_target_only_warns(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/guide.md").write_text("x")
            errors, warnings = hygiene.link_issues(root, "docs/guide.md", "[run](../run/qa-x/evidence/report.json)")
            self.assertEqual(errors, [])
            self.assertEqual(warnings, ["docs/guide.md: evidence target missing ../run/qa-x/evidence/report.json"])


class RepositoryState(unittest.TestCase):
    def test_tracked_repository_passes_the_gate(self):
        root = Path(__file__).resolve().parents[1]
        report = hygiene.audit(root)
        self.assertEqual(report["errors"], [], report["errors"])
        self.assertEqual(report["warnings"], [], report["warnings"])


class EvidenceArchive(unittest.TestCase):
    """The documentation cites archived evidence, never the disposable QA trees."""

    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]
        spec = importlib.util.spec_from_file_location(
            "archive_run_evidence", self.root / "tools/archive-run-evidence.py"
        )
        self.archive = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.archive)

    def test_no_tracked_document_cites_the_qa_trees(self):
        references, missing = self.archive.collect(self.root)
        self.assertEqual(references, {}, sorted(references)[:5])
        self.assertEqual(missing, [])

    def test_manifest_matches_the_archived_files(self):
        self.assertEqual(self.archive.check(self.root), 0)


if __name__ == "__main__":
    unittest.main()
