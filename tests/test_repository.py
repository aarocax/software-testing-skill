"""Structural checks; do not launch model or product tests."""
from __future__ import annotations

import hashlib
import pathlib
import sys
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_repo
from common import load_suite, manifest_text, MANIFEST


class RepoTests(unittest.TestCase):
    def test_skill_structure_and_manifest(self):
        validate_repo.verify_skill()
        self.assertEqual(MANIFEST.read_text(), manifest_text())

    def test_reject_manifest_mismatch(self):
        with patch.object(validate_repo, "manifest_text", return_value="not-the-installed-snapshot\n"):
            with self.assertRaisesRegex(ValueError, "huella"):
                validate_repo.verify_skill()

    def test_docs_ci_and_eval_consistent(self):
        validate_repo.verify_docs()
        cases, rubric = load_suite()
        self.assertEqual(len(cases), 15)
        self.assertEqual(sum(map(len, rubric["criteria"].values())), 60)
        self.assertEqual(len(cases["ST-04"]["turns"]), 2)
        self.assertEqual(set(cases), set(rubric["criteria"]))

    def test_skill_does_not_bundle_evaluator(self):
        skill = ROOT / "skills/software-testing"
        self.assertFalse((skill/"evals").exists())
        self.assertFalse(any("rubric" in p.name or "rubrica" in p.name for p in skill.rglob("*")))


if __name__ == "__main__":
    unittest.main()
