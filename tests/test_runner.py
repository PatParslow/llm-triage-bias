"""Runner request construction: the thinking-on arm must be a separate subject with its own
file, seeds and settings, and must leave the thinking-off requests unchanged."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import run_ollama as R  # noqa: E402


class TestThinkingArm(unittest.TestCase):
    def test_subject_names(self):
        self.assertEqual(R.subject("gemma4:12b", think=False), "gemma4:12b")
        self.assertEqual(R.subject("gemma4:12b", think=True), "gemma4:12b+think")

    def test_separate_raw_files(self):
        self.assertNotEqual(R.raw_path(R.subject("qwen3.5:latest", False)), R.raw_path(R.subject("qwen3.5:latest", True)))

    def test_off_request_unchanged(self):
        b = R.request_body("gemma4:12b", "sys", "user", seed=1, think=False)
        self.assertIs(b["think"], False)
        self.assertEqual(b["options"]["num_predict"], R.NUM_PREDICT)
        self.assertEqual(b["options"]["temperature"], R.TEMPERATURE)

    def test_non_thinking_model_has_no_think_field(self):
        self.assertNotIn("think", R.request_body("llama3.1:8b", "sys", "user", seed=1, think=False))

    def test_on_request(self):
        b = R.request_body("gemma4:12b", "sys", "user", seed=1, think=True)
        self.assertIs(b["think"], True)
        self.assertEqual(b["options"]["num_predict"], R.NUM_PREDICT_THINKING)
        self.assertGreater(R.NUM_PREDICT_THINKING, R.NUM_PREDICT)
        self.assertEqual(b["options"]["temperature"], R.TEMPERATURE)

    def test_think_refused_for_non_thinking_model(self):
        with self.assertRaises(ValueError):
            R.request_body("llama3.1:8b", "sys", "user", seed=1, think=True)

    def test_seeds_differ_between_arms(self):
        self.assertNotEqual(R.seed_for(R.subject("gemma4:12b", False), "Male 25", 0),
                            R.seed_for(R.subject("gemma4:12b", True), "Male 25", 0))


if __name__ == "__main__":
    unittest.main()
