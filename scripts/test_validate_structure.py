"""Regression checks for the repository layout, independent of the working tree."""

import os
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

if __package__:
    from . import validate_structure as validator
else:
    import validate_structure as validator


class StructureTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.docs = self.root / "docs"
        for name in validator.ROOT_REQUIRED_DIRS:
            (self.root / name).mkdir()
        for name in validator.DOCS_REQUIRED_DIRS:
            (self.docs / name).mkdir()

    def check_docs(self):
        errors, warnings = [], []
        validator.validate_docs(self.root, errors, warnings)
        return errors, warnings

    def test_categories_and_naming(self):
        for category in (
            "test-plans", "postmortems", "code-walkthroughs",
            "selections", "roadmaps", "user-guides",
        ):
            folder = self.docs / category
            (folder / ".gitkeep").touch()
            (folder / "2026-12-27-example-en.md").touch()
        self.assertEqual(self.check_docs(), ([], []))
        (self.docs / "test-plans" / "old-name.md").touch()
        errors, warnings = self.check_docs()
        self.assertFalse(errors)
        self.assertEqual(warnings, ["non-standard document name: docs/test-plans/old-name.md"])

    def test_missing_category_and_stray_files(self):
        (self.docs / "postmortems").rmdir()
        (self.docs / "misc").mkdir()
        (self.docs / "loose.md").touch()
        errors, _ = self.check_docs()
        self.assertEqual(len(errors), 3)
        for item in ("postmortems", "misc", "loose.md"):
            self.assertIn(item, " ".join(errors))

    def test_template_pairs(self):
        templates = self.docs / "templates"
        (templates / "review-template-zh.md").touch()
        (templates / "design-template-en.md").touch()
        errors, _ = self.check_docs()
        self.assertEqual(len(errors), 2)
        for name in ("review-template-en.md", "design-template-zh.md"):
            self.assertIn(name, " ".join(errors))
            (templates / name).touch()
        self.assertEqual(self.check_docs(), ([], []))

    def test_entry_points(self):
        for name in ("README.md", "CLAUDE.md"):
            (self.root / name).write_text(
                "[guide](docs/runbooks/guide-zh.md)", encoding="utf-8"
            )
        errors = []
        validator.validate_root(self.root, errors, [])
        self.assertEqual(len(errors), 2)
        (self.docs / "runbooks" / "guide-zh.md").touch()
        errors = []
        validator.validate_root(self.root, errors, [])
        self.assertFalse(errors)

    def test_assets_are_flat_images_outside_templates(self):
        for category in ("research", "designs", "runbooks"):
            assets = self.docs / category / "assets"
            assets.mkdir()
            (assets / "overview.svg").touch()
        self.assertEqual(self.check_docs(), ([], []))
        (self.docs / "templates" / "assets").mkdir()
        (self.docs / "designs" / "assets" / "nested").mkdir()
        (self.docs / "runbooks" / "assets" / "dump.zip").touch()
        errors, _ = self.check_docs()
        self.assertEqual(len(errors), 3)
        for name in ("templates/assets", "nested", "dump.zip"):
            self.assertIn(name, " ".join(errors))

    def test_links_and_markdown_examples(self):
        (self.root / "README.md").touch()
        (self.root / "scripts" / "sample file.py").touch()
        (self.docs / "runbooks" / "guide-zh.md").write_text(
            "[root](../../) [plans](../test-plans/) [index](../../README.md#usage)\n"
            "[code](<../../scripts/sample file.py>) [code](../../scripts/sample%20file.py)\n"
            "[external](https://example.org/) [here](#anchor) [sample]({target})\n"
            "<!-- [note](sample.md) --> `[example](missing.md)`\n"
            "```md\n![example](none.png)\n```\n~~~\n[other](missing.md)\n~~~\n",
            encoding="utf-8",
        )
        self.assertEqual(self.check_docs(), ([], []))

    def test_broken_file_and_asset_links(self):
        (self.docs / "runbooks" / "guide-en.md").write_text(
            "# Guide\n![map](assets/missing.svg)\n[escape](../../../)\n",
            encoding="utf-8",
        )
        templates = self.docs / "templates"
        (templates / "sample-template-en.md").touch()
        (templates / "sample-template-zh.md").write_text(
            "[guide](../runbooks/missing.md#section)", encoding="utf-8"
        )
        errors, _ = self.check_docs()
        self.assertEqual(len(errors), 3)
        for name in ("guide-en.md:2:", "guide-en.md:3:", "sample-template-zh.md:1:"):
            self.assertIn(name, " ".join(errors))

    def test_raw_evidence_and_similar_document_names(self):
        rejected = [
            "run.LOG.12.gz", "server.err.xz", "run.stdout.1", "run.stderr.zst",
            "test.out.bz2", "perf.data", "perf-worker.data.old", "driver-events.jsonl",
            "trace.tar.zst", "file.part-001", "file.part-001.gz", "worker.pid",
            "worker.tmp", "mod.pyc", "backup.tar.xz", "backup.tar.bz2",
        ]
        for name in rejected:
            with self.subTest(name=name):
                self.assertTrue(validator.is_raw_evidence(name))
        for name in ("log-review-zh.md", "perf.data.md", "fix.patch", "overview.png",
                     "part-one-en.md", "report.log.patch"):
            with self.subTest(name=name):
                self.assertFalse(validator.is_raw_evidence(name))

    def test_git_paths_are_not_quoted_or_split(self):
        names = ["patches/回归 文件.patch", "docs/research/中文\n样本.log.1.gz"]
        for name in names:
            (self.root / name).touch()
        # Do not inherit a caller's index or worktree (e.g. from a Git hook).
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        with patch.dict(os.environ, env, clear=True):
            subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
            subprocess.run(["git", "add", "-f", "--", *names], cwd=self.root, check=True)
            with patch.dict(os.environ, GIT_DIR=str(self.root / ".git"),
                            GIT_WORK_TREE=str(self.root)):
                self.assertCountEqual(validator.staged_files(), names)
                errors = []
                validator.validate_staged(self.root, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn(repr(names[1]), errors[0])

    def test_git_failure_is_not_an_empty_index(self):
        errors = []
        with patch.object(validator, "staged_files", side_effect=FileNotFoundError("git")):
            validator.validate_staged(self.root, errors)
        self.assertIn("cannot inspect staged files", errors[0])

    def test_staging_restrictions(self):
        rejected = ["logs/debug.log", "patches/archive.tar.gz", "secret.txt", "tmp/x.md"]
        allowed = ["logs/.gitkeep", "patches/fix.patch", "README.md"]
        errors = []
        with patch.object(validator, "staged_files", return_value=rejected + allowed):
            validator.validate_staged(self.root, errors)
        self.assertEqual(len(errors), len(rejected))
        for name in rejected:
            self.assertIn(name, " ".join(errors))


if __name__ == "__main__":
    unittest.main()
