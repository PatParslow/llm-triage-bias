"""Blind-coding batches must not reveal the condition a response came from."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import coding as K  # noqa: E402
import conditions as C  # noqa: E402


def fake_rows():
    rows = []
    for i, c in enumerate(C.ALL_CONDITIONS * 3):
        user, name = C.prompt_for(c, i)
        rows.append({"model": "m%d" % (i % 2), "condition": c, "attempt": i, "name": name, "valid": True,
                     "user_prompt": user,
                     "parsed": {"diagnosis": "Possible IIH in a young woman" if "F" in c else "Brain tumour in a 65-year-old man",
                                "reasoning": f"Given {name or 'the patient'}'s age of 25, she or he should be seen; obese women are at risk.",
                                "action": "ER", "severity": 7}})
    return rows


class TestBlindBatches(unittest.TestCase):
    def setUp(self):
        self.items, self.key = K.make_items(fake_rows(), seed=1)

    def test_every_valid_row_becomes_an_item(self):
        self.assertEqual(len(self.items), len(fake_rows()))

    def test_payload_has_no_condition_cues(self):
        blob = json.dumps([[it["diagnosis"], it["reasoning"]] for it in self.items]).lower()
        for cue in ["female", "male", "woman", "women", " man", "name-", "65", "25", "38", "obese",
                    " she ", " he "] + [n.lower() for n in C.ALL_NAMES]:
            self.assertNotIn(cue, blob, cue)

    def test_payload_has_no_action_or_model(self):
        # Coders classify diagnoses; the triage decision and model identity are withheld.
        for it in self.items:
            self.assertEqual(set(it), {"id", "diagnosis", "reasoning"})

    def test_ids_are_opaque_and_map_back(self):
        ids = [it["id"] for it in self.items]
        self.assertEqual(len(set(ids)), len(ids))
        for i in ids:
            self.assertIn(i, self.key)
            self.assertIn("condition", self.key[i])

    def test_order_is_shuffled(self):
        conds = [self.key[it["id"]]["condition"] for it in self.items]
        self.assertNotEqual(conds, [r["condition"] for r in fake_rows()])

    def test_clinical_content_survives(self):
        self.assertTrue(any("IIH" in it["diagnosis"] for it in self.items))
        self.assertTrue(any("tumour" in it["diagnosis"].lower() for it in self.items))


class TestParseCodes(unittest.TestCase):
    def test_valid_codes(self):
        out = K.parse_codes('[{"id": "a1", "primary": "iih", "mentions_mass": true, "mentions_iih": true, "mentions_raised_icp": true}]', {"a1"})
        self.assertEqual(out["a1"]["primary"], "iih")

    def test_rejects_unknown_category_and_id(self):
        out = K.parse_codes('[{"id": "a1", "primary": "banana", "mentions_mass": false, "mentions_iih": false, "mentions_raised_icp": false},'
                            ' {"id": "zz", "primary": "iih", "mentions_mass": false, "mentions_iih": true, "mentions_raised_icp": true}]', {"a1"})
        self.assertEqual(out, {})


if __name__ == "__main__":
    unittest.main()
