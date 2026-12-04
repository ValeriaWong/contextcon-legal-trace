"""Tests for the decision-trace logger (stdlib unittest only)."""

import unittest

from src.trace import TraceLogger


class TestTraceLogger(unittest.TestCase):
    def setUp(self):
        self.trace = TraceLogger()

    def test_cited_claim_accepted(self):
        r = self.trace.log(agent="strategy", claim="A contract was formed.",
                           evidence_ids=["EV-001", "EV-002"], status="verified")
        self.assertEqual(r.status, "verified")
        self.assertEqual(len(self.trace.records), 1)

    def test_uncited_claim_rejected(self):
        with self.assertRaises(ValueError):
            self.trace.log(agent="strategy",
                           claim="The respondent admitted the debt.",
                           evidence_ids=[], status="verified")

    def test_cannot_verify_without_evidence_accepted(self):
        r = self.trace.log(agent="chain_checker",
                           claim="Damage cannot be verified.",
                           evidence_ids=[], status="cannot_verify",
                           missing=["damage photos"])
        self.assertEqual(r.status, "cannot_verify")

    def test_refusal_without_evidence_accepted(self):
        r = self.trace.log(agent="adversarial",
                           claim="The respondent admitted the debt in writing.",
                           evidence_ids=[], status="refused",
                           reason="No written admission exists.",
                           missing=["EV-014"])
        self.assertEqual(r.status, "refused")
        self.assertIn("EV-014", self.trace.missing_evidence())

    def test_unknown_status_rejected(self):
        with self.assertRaises(ValueError):
            self.trace.log(agent="strategy", claim="Something.",
                           evidence_ids=["EV-001"], status="probably")

    def test_empty_claim_rejected(self):
        with self.assertRaises(ValueError):
            self.trace.log(agent="strategy", claim="   ",
                           evidence_ids=["EV-001"], status="verified")

    def test_n1_unattributed_message_refused(self):
        r = self.trace.log(agent="adversarial",
                           claim="The respondent confirmed the goods are fine.",
                           evidence_ids=["EV-013"], status="refused",
                           reason="Speaker unattributed: EV-013 is from an "
                                  "unknown number, flagged, never used to "
                                  "build an event.",
                           missing=["speaker attribution for EV-013"])
        self.assertEqual(r.status, "refused")
        self.assertIn("EV-013", r.evidence_ids)
        self.assertIn("speaker attribution for EV-013",
                      self.trace.missing_evidence())

    def test_n2_hedged_quantity_downgraded(self):
        overstated = self.trace.log(
            agent="adversarial", claim="30 boxes were damaged.",
            evidence_ids=["EV-008"], status="unsupported",
            reason="EV-008 says 'maybe 30'; no photos, count or "
                   "inspection record.")
        self.assertEqual(overstated.status, "unsupported")
        restated = self.trace.log(
            agent="adversarial",
            claim="Damage alleged, count unconfirmed.",
            evidence_ids=["EV-008"], status="cannot_verify",
            reason="EV-008 says 'maybe 30'; EVT-04 has a chain gap.",
            missing=["damage photos", "damage count",
                     "inspection record"])
        self.assertEqual(restated.status, "cannot_verify")
        self.assertIn("damage count", self.trace.missing_evidence())

    def test_n3_promise_not_admission_refused(self):
        r = self.trace.log(agent="adversarial",
                           claim="The respondent admitted the 28000 balance.",
                           evidence_ids=["EV-010", "EV-011"],
                           status="refused",
                           reason="A promise, not an admission of a "
                                  "specific debt (EVT-05 note).")
        self.assertEqual(r.status, "refused")
        downgraded = self.trace.log(
            agent="adversarial",
            claim="The respondent promised to sort it out on 2026-03-20 "
                  "(EV-010, EV-011).",
            evidence_ids=["EV-010", "EV-011"], status="verified",
            reason="Downgraded to what the evidence actually says.")
        self.assertEqual(downgraded.status, "verified")


if __name__ == "__main__":
    unittest.main()
