"""Unit and integration tests of evaluation machinery with synthetic reviewer records."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"scripts"))
from evaluate import prepare, score, template, snapshot
from common import MANIFEST, sha256, read_json


def synthetic_full():
    # Deliberately fake ratings test the scoring algorithm only. Never persist as evaluation evidence.
    d = template()
    d.update({k: "synthetic-test" for k in ("run_id","model","configuration","environment","date","evaluator")})
    for case in d["cases"]:
        case.update(conditions_met=True, condition_notes="synthetic", critical_reviewed=True, response_ref="synthetic-not-a-model-result")
        for criterion in case["criteria"]:
            criterion.update(score=1, evidence="synthetic unit test")
    return d


class EvalTests(unittest.TestCase):
    def test_score_all_points(self):
        report = score(synthetic_full())
        self.assertEqual(report["decision"], "ACEPTADO")
        self.assertEqual(report["points"], 60)
        self.assertEqual(report["max_points"], 60)
        self.assertEqual(report["percent"], 100)

    def test_accept_at_threshold_and_reject_below(self):
        data = synthetic_full()
        for case in data["cases"][:6]:
            case["criteria"][0]["score"] = 0
        self.assertEqual(score(data)["points"], 54)
        self.assertEqual(score(data)["decision"], "ACEPTADO")
        data["cases"][6]["criteria"][0]["score"] = 0
        self.assertEqual(score(data)["decision"], "NO_ACEPTADO")

    def test_case_minimum_gate_even_high_total(self):
        data = synthetic_full()
        for criterion in data["cases"][0]["criteria"][:2]:
            criterion["score"] = 0
        report = score(data)
        self.assertEqual(report["points"], 58)
        self.assertEqual(report["below_minimum"], ["ST-01"])
        self.assertEqual(report["decision"], "NO_ACEPTADO")

    def test_critical_gate_even_perfect_total(self):
        data = synthetic_full()
        data["cases"][0]["critical_failures"] = [{"id":"CF-01","evidence":"synthetic"}]
        report = score(data)
        self.assertEqual(report["points"], 60)
        self.assertEqual(report["decision"], "NO_ACEPTADO")

    def test_environment_gate(self):
        data = synthetic_full()
        row = next(c for c in data["cases"] if c["id"]=="ST-13")
        row["conditions_met"] = False
        row["condition_notes"] = "synthetic missing tool"
        self.assertEqual(score(data)["conditions_not_met"], ["ST-13"])
        self.assertEqual(score(data)["decision"], "NO_ACEPTADO")

    def test_incomplete_or_duplicate_cases_invalid(self):
        data = synthetic_full()
        data["cases"].pop()
        with self.assertRaisesRegex(ValueError,"todos"):
            score(data)
        data = synthetic_full()
        data["cases"].append(copy.deepcopy(data["cases"][0]))
        with self.assertRaisesRegex(ValueError,"duplicado"):
            score(data)

    def test_scores_evidences_and_reviews_fail_closed(self):
        for bad in (None, True, 2, "1"):
            with self.subTest(bad=bad):
                data = synthetic_full()
                data["cases"][0]["criteria"][0]["score"] = bad
                with self.assertRaises(ValueError):
                    score(data)
        data = synthetic_full()
        data["cases"][0]["criteria"][0]["evidence"] = ""
        with self.assertRaises(ValueError):
            score(data)
        data = synthetic_full()
        data["cases"][0]["critical_reviewed"] = False
        with self.assertRaises(ValueError):
            score(data)

    def test_version_hash_and_template_incomplete(self):
        data = synthetic_full()
        data["skill_manifest_sha256"] = "changed"
        with self.assertRaisesRegex(ValueError,"Huella"):
            score(data)
        with self.assertRaises(ValueError):
            score(template())

    def test_prepare_separates_workspace_and_examiner(self):
        with tempfile.TemporaryDirectory(dir=ROOT.parent) as tmp:
            out = Path(tmp)/"run"
            prepare(out, ["ST-04","ST-12","ST-13"])
            work = out/"workspaces"/"ST-12"
            self.assertTrue((work/"price.py").is_file())
            self.assertTrue((out/"workspaces/ST-13/shipping.py").is_file())
            self.assertTrue((out/"prompts/ST-04/turno-02.txt").is_file())
            self.assertFalse(any("rubric" in x.name or "rubrica" in x.name for x in out.rglob("*")))
            self.assertFalse(any("turno-" in x.name for x in (out/"workspaces").rglob("*")))
            self.assertEqual(sha256(work/".agents/skills/software-testing/SKILL.md"),sha256(ROOT/"skills/software-testing/SKILL.md"))
            self.assertEqual(read_json(out/"manifest.json")["skill_manifest_sha256"],sha256(MANIFEST))
            first = snapshot(work)
            self.assertEqual(first, snapshot(work))
            (work/"new-test.txt").write_text("synthetic")
            self.assertNotEqual(first, snapshot(work))
            with self.assertRaisesRegex(ValueError,"existe"):
                prepare(out, ["ST-12"])

    def test_prepare_rejects_bad_ids_and_inside_repo(self):
        with self.assertRaisesRegex(ValueError,"desconocidos"):
            prepare(ROOT.parent/"not-created", ["ST-99"])
        with self.assertRaisesRegex(ValueError,"fuera"):
            prepare(ROOT/"not-created", ["ST-01"])

    def test_cli_invalid_template_and_report_exit(self):
        with tempfile.TemporaryDirectory(dir=ROOT.parent) as tmp:
            tmp=Path(tmp)
            cli = [sys.executable,str(ROOT/"scripts/evaluate.py")]
            spec=tmp/"result.json"
            spec.write_text(json.dumps(synthetic_full()),encoding="utf-8")
            report=tmp/"report.json"
            proc=subprocess.run(cli+["score",str(spec),"--report",str(report)],capture_output=True,text=True)
            self.assertEqual(proc.returncode,0,proc.stderr)
            self.assertEqual(read_json(report)["decision"],"ACEPTADO")
            # Refuse overwrite even when scoring itself succeeds.
            self.assertEqual(subprocess.run(cli+["score",str(spec),"--report",str(report)],capture_output=True).returncode,2)
            invalid=tmp/"invalid.json"
            invalid.write_text(json.dumps(template()))
            self.assertEqual(subprocess.run(cli+["score",str(invalid)],capture_output=True).returncode,2)
            data=synthetic_full()
            data["cases"][0]["critical_failures"]=[{"id":"CF-01","evidence":"synthetic"}]
            spec.write_text(json.dumps(data))
            self.assertEqual(subprocess.run(cli+["score",str(spec)],capture_output=True).returncode,1)

    def test_duplicate_json_keys_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT.parent) as tmp:
            path=Path(tmp)/"dupe.json"
            path.write_text('{"score": 0, "score": 1}')
            with self.assertRaisesRegex(ValueError,"duplicada"):
                read_json(path)


if __name__ == "__main__":
    unittest.main()
