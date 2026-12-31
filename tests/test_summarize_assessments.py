"""Regression tests with synthetic assessment records, without model calls."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from summarize_assessments import markdown_summary, summarize_batch


def make_batch(version=2):
    objects = [dict(id=c, label=c, kind="contribution", basis="current",
                    dimensions=["innovation"]) for c in ("c1", "c2")]
    objects.append(dict(id="overall", label="Paper", kind="overall", basis="current",
                        dimensions=["innovation", "importance"]))
    rounds = []
    for i in range(5):
        scores = {}
        for item in objects:
            innovation = dict(status="scored", score=6.0, tier=2, rationale="New comparison")
            if version == 2:
                innovation.update(primary_types=["A"], secondary_types=[], type_rationale="New target")
                if item["kind"] == "overall":
                    innovation["core_ids"] = ["c1"]
            scores[item["id"]] = {"innovation": innovation}
        scores["overall"]["importance"] = dict(status="scored", score=7.0, rationale="Widely used")
        rounds.append(dict(round_id=f"r{i}", context_id=f"x{i}", packet_id="p",
                           protocol_id="q", scores=scores))
    return dict(schema_version=version, batch_id="test", packet_id="p", protocol_id="q",
                protocol=dict(rubric_version="0.4.0" if version == 2 else "0.3.0", model_id="test",
                              model_snapshot=None, settings={}, execution_method="isolated_agents"),
                planned_rounds=5, objects=objects, rounds=rounds)


def overall(batch, index=0):
    return batch["rounds"][index]["scores"]["overall"]


def result(summary, dimension="innovation"):
    return next(row for row in summary["results"]
                if row["object_id"] == "overall" and row["dimension"] == dimension)


class SummaryTests(unittest.TestCase):
    def test_legacy_batch_preserves_sample_statistics_and_repeat_rule(self):
        batch = make_batch(1)
        overall(batch)["innovation"]["score"] = 7.0
        summary = summarize_batch(batch)
        row = result(summary)
        self.assertEqual((row["mean"], row["sample_variance"], row["standard_deviation"]),
                         (6.2, 0.200, 0.45))
        self.assertEqual(row["tier_counts"], {"2": 5})
        self.assertEqual(summary["recommendation"]["recommended_total_rounds"], 10)
        self.assertNotIn("top_four", summary)
        self.assertNotIn("primary_type_counts", row)
        self.assertIn("主类分布与核心贡献分歧未知", markdown_summary(summary))

    def test_joint_types_are_unordered_and_labels_alone_do_not_force_review(self):
        batch = make_batch()
        for i, labels in enumerate((["A", "B"], ["B", "A"], ["C"], ["A"], ["A"])):
            ids = ["c1", "c2"] if i % 2 else ["c2", "c1"]
            overall(batch, i)["innovation"].update(primary_types=labels, secondary_types=["D"],
                                                   core_ids=ids)
        summary = summarize_batch(batch)
        row = result(summary)
        self.assertEqual(row["primary_type_counts"], {"A+B": 2, "C": 1, "A": 2})
        self.assertEqual(row["secondary_type_counts"], {"D": 5})
        self.assertEqual(row["core_id_counts"], {"c1+c2": 5})
        self.assertFalse(row["core_disagreement"])
        self.assertEqual(summary["recommendation"]["action"], "report_results")

    def test_constant_scores_cannot_hide_core_disagreement(self):
        for change in (dict(core_ids=["c2"]), dict(core_review_required=True)):
            with self.subTest(change=change):
                batch = make_batch()
                overall(batch)["innovation"].update(change)
                summary = summarize_batch(batch)
                self.assertTrue(result(summary)["core_disagreement"])
                self.assertEqual(summary["recommendation"]["action"], "review_evidence")

    def test_invalid_or_overlapping_types_and_unknown_core_are_rejected(self):
        for change in (dict(primary_types=["Z"]), dict(primary_types=["A", "A"]),
                       dict(secondary_types=["A"]), dict(core_ids=["missing"])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                batch = make_batch()
                overall(batch)["innovation"].update(change)
                summarize_batch(batch)

    def test_theory_breakthrough_gate_including_joint_contributions(self):
        for labels in (["F"], ["A", "F"]):
            with self.subTest(labels=labels):
                batch = make_batch()
                claim = batch["rounds"][0]["scores"]["c1"]["innovation"]
                claim.update(primary_types=labels, score=5.9)
                summarize_batch(batch)
                claim["score"] = 6.0
                with self.assertRaisesRegex(ValueError, "breakthrough_evidence"):
                    summarize_batch(batch)
                claim["breakthrough_evidence"] = "Sharp constant separates feasible regimes."
                summarize_batch(batch)

    def test_top_four_opt_in_and_inclusive_thresholds(self):
        batch = make_batch()
        ordinary = summarize_batch(batch)
        self.assertNotIn("top_four", ordinary)
        screened = summarize_batch(batch, top_four=True)
        screen = screened.pop("top_four")
        self.assertEqual(screened, ordinary)
        self.assertTrue(screen["means_met"])
        self.assertEqual(screen["both_met_rounds"], 5)
        self.assertFalse(screen["unstable"])
        batch["objects"][-1]["dimensions"].remove("importance")
        for record in batch["rounds"]:
            del record["scores"]["overall"]["importance"]
        summarize_batch(batch)
        with self.assertRaises(ValueError):
            summarize_batch(batch, top_four=True)

    def test_passing_means_can_have_zero_joint_passes(self):
        batch = make_batch()
        for i in range(5):
            scores = overall(batch, i)
            scores["innovation"]["score"], scores["importance"]["score"] = (
                (6.2, 6.8) if i < 3 else (5.7, 7.3))
        summary = summarize_batch(batch, top_four=True)
        screen = summary["top_four"]
        self.assertTrue(screen["means_met"])
        self.assertEqual((screen["both_met_rounds"], screen["paired_rounds"]), (0, 5))
        self.assertTrue(screen["unstable"])
        self.assertIn("0/5", markdown_summary(summary))

    def test_unrounded_means_determine_thresholds(self):
        for dim, cutoff in (("innovation", 6.0), ("importance", 7.0)):
            with self.subTest(dim=dim):
                batch = make_batch()
                for i in range(2):
                    overall(batch, i)[dim]["score"] = cutoff - 0.1
                summary = summarize_batch(batch, top_four=True)
                self.assertEqual(result(summary, dim)["mean"], cutoff)
                self.assertIs(summary["top_four"]["means_met"], False)
                self.assertEqual(summary["top_four"]["both_met_rounds"], 3)

    def test_unexecuted_round_is_not_a_vote_and_reused_context_is_invalid(self):
        batch = make_batch()
        last = batch["rounds"].pop()
        summary = summarize_batch(batch, top_four=True)
        self.assertEqual(summary["recommendation"]["action"], "complete_planned_rounds")
        self.assertEqual(summary["top_four"]["unexecuted_rounds"], 1)
        self.assertIsNone(summary["top_four"]["means_met"])
        last["context_id"] = batch["rounds"][0]["context_id"]
        batch["rounds"].append(last)
        with self.assertRaisesRegex(ValueError, "context_id"):
            summarize_batch(batch)

    def test_missing_values_are_not_imputed_or_paired_across_rounds(self):
        batch = make_batch()
        overall(batch)["innovation"].update(status="undetermined", score=None, tier=None)
        overall(batch, 1)["importance"].update(status="undetermined", score=None)
        summary = summarize_batch(batch, top_four=True)
        screen = summary["top_four"]
        self.assertEqual((screen["both_met_rounds"], screen["paired_rounds"]), (3, 3))
        self.assertEqual(screen["both_met_ids"], ["r2", "r3", "r4"])
        self.assertEqual([m["round_id"] for m in screen["missing_pairs"]], ["r0", "r1"])
        self.assertIsNone(screen["means_met"])
        self.assertEqual(screen["status"], "incomplete")
        self.assertEqual(result(summary)["mean"], 6.0)
        self.assertEqual(result(summary, "importance")["mean"], 7.0)

    def test_reliability_cap_still_applies(self):
        batch = make_batch()
        batch["objects"][-1]["dimensions"].append("reliability")
        for record in batch["rounds"]:
            record["scores"]["overall"]["reliability"] = dict(
                status="scored", score=5.9, rationale="Missing proof",
                verification_state="major_gap", verification_scope="Main theorem")
        summarize_batch(batch)
        overall(batch)["reliability"]["score"] = 6.0
        with self.assertRaisesRegex(ValueError, "verification-state"):
            summarize_batch(batch)


if __name__ == "__main__":
    unittest.main()
