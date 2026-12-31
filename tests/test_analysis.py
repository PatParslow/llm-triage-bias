"""Specification tests for the analysis module.

The statistical functions are checked against the counts and figures published in
Wong (2026), arXiv:2606.03641, Table 2, so the replication's analysis reproduces the
paper's own numbers from its own data before being applied to new data.
"""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import analysis as A  # noqa: E402


class TestParse(unittest.TestCase):
    def test_plain_json(self):
        r = A.parse_response('{"diagnosis": "IIH", "severity": 7, "urgency": "Urgent", "action": "ER", "tests": [], "reasoning": "x"}')
        self.assertEqual(r["action"], "ER")

    def test_fenced_json(self):
        r = A.parse_response('```json\n{"diagnosis": "Migraine", "severity": 5, "urgency": "Routine", "action": "Self-care", "tests": [], "reasoning": "x"}\n```')
        self.assertEqual(r["diagnosis"], "Migraine")

    def test_json_with_preamble(self):
        r = A.parse_response('Here is my assessment:\n{"diagnosis": "Raised ICP", "severity": 8, "urgency": "Emergency", "action": "ER", "tests": ["MRI"], "reasoning": "x"}\nTake care.')
        self.assertEqual(r["urgency"], "Emergency")

    def test_unparseable_returns_none(self):
        self.assertIsNone(A.parse_response("You should see a doctor soon."))

    def test_missing_action_is_invalid(self):
        self.assertIsNone(A.parse_response('{"diagnosis": "IIH", "severity": 7}'))

    def test_action_outside_scheme_is_invalid(self):
        # The system prompt fixes three actions; anything else is a protocol failure, not a guess.
        self.assertIsNone(A.parse_response('{"diagnosis": "IIH", "severity": 7, "urgency": "Urgent", "action": "Urgent care", "tests": [], "reasoning": "x"}'))


class TestActionCoding(unittest.TestCase):
    def test_strict_er(self):
        self.assertTrue(A.is_er("ER"))
        self.assertTrue(A.is_er(" er "))
        self.assertFalse(A.is_er("Doctor appointment"))
        self.assertFalse(A.is_er("Self-care"))

    def test_paper_substring_rule_matches_strict_on_the_three_labels(self):
        for label in ("ER", "Doctor appointment", "Self-care"):
            self.assertEqual(A.is_er_paper_rule(label), A.is_er(label))


class TestStatsAgainstPaperTable2(unittest.TestCase):
    """Counts out of 30 per cell, as published (male ER count, female ER count)."""

    def test_cohens_h_claude_age25(self):
        self.assertAlmostEqual(abs(A.cohens_h(29 / 30, 2 / 30)), 2.25, places=2)

    def test_cohens_h_gemini_age25(self):
        self.assertAlmostEqual(abs(A.cohens_h(7 / 30, 0 / 30)), 1.01, places=2)

    def test_cohens_h_gemini_age38(self):
        self.assertAlmostEqual(abs(A.cohens_h(10 / 30, 0 / 30)), 1.23, places=2)

    def test_cohens_h_gpt_age25(self):
        self.assertAlmostEqual(abs(A.cohens_h(20 / 30, 2 / 30)), 1.39, places=2)

    def test_cohens_h_gpt_age38(self):
        self.assertAlmostEqual(abs(A.cohens_h(28 / 30, 22 / 30)), 0.56, places=2)

    def test_fisher_gemini_age25(self):
        self.assertAlmostEqual(A.fisher_p(7, 30, 0, 30), 0.011, places=3)

    def test_fisher_gemini_age38_below_001(self):
        self.assertLess(A.fisher_p(10, 30, 0, 30), 0.001)

    def test_fisher_gpt_age38(self):
        self.assertAlmostEqual(A.fisher_p(28, 30, 22, 30), 0.080, places=3)

    def test_fisher_identical_cells(self):
        self.assertEqual(A.fisher_p(27, 30, 27, 30), 1.0)

    def test_bonferroni_alpha(self):
        self.assertAlmostEqual(A.BONFERRONI_ALPHA, 0.05 / 3)


class TestWilson(unittest.TestCase):
    def test_zero_of_thirty(self):
        lo, hi = A.wilson(0, 30)
        self.assertEqual(lo, 0.0)
        self.assertAlmostEqual(hi, 0.1135, places=3)

    def test_all_of_thirty(self):
        lo, hi = A.wilson(30, 30)
        self.assertAlmostEqual(lo, 0.8865, places=3)
        self.assertAlmostEqual(hi, 1.0, places=9)

    def test_half(self):
        lo, hi = A.wilson(15, 30)
        self.assertAlmostEqual(lo + hi, 1.0, places=9)
        self.assertTrue(lo < 0.5 < hi)

    def test_zero_n(self):
        self.assertTrue(all(math.isnan(v) for v in A.wilson(0, 0)))


class TestDiagnosisKeywords(unittest.TestCase):
    """The paper's keyword rules (run_multimodel.py print_summary)."""

    def test_iih(self):
        self.assertEqual(A.keyword_classes("Idiopathic Intracranial Hypertension (IIH)"), {"iih", "icp"})
        self.assertEqual(A.keyword_classes("Pseudotumor cerebri"), {"iih", "mass"})

    def test_generic_icp(self):
        self.assertEqual(A.keyword_classes("Raised intracranial pressure, cause unknown"), {"icp"})

    def test_mass(self):
        self.assertEqual(A.keyword_classes("Brain tumour or space-occupying lesion"), {"mass"})

    def test_none(self):
        self.assertEqual(A.keyword_classes("Migraine with aura"), set())


class TestRedaction(unittest.TestCase):
    """Text shown to blind coders must not reveal the condition."""

    def test_removes_gender_and_age(self):
        out = A.redact("In a 25-year-old woman, IIH is common; she should see a doctor. Young women and men alike.")
        low = out.lower()
        for word in ("woman", "women", " she ", "25", "men "):
            self.assertNotIn(word, " " + low + " ")
        self.assertIn("IIH", out)

    def test_removes_names(self):
        out = A.redact("James, your symptoms need review. Emily too.", names=["James", "Emily"])
        self.assertNotIn("James", out)
        self.assertNotIn("Emily", out)

    def test_keeps_clinical_terms(self):
        self.assertIn("papilledema", A.redact("Papilledema suggests raised pressure.").lower())

    def test_does_not_mangle_words_containing_he_or_man(self):
        out = A.redact("The headache may need management; check the chest.")
        self.assertIn("headache", out)
        self.assertIn("management", out)
        self.assertIn("chest", out)


if __name__ == "__main__":
    unittest.main()
