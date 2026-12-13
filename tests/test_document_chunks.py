"""Regression tests with synthetic text and no network clients."""
import importlib.util
from pathlib import Path
import unittest


module_path = (Path(__file__).resolve().parents[1] /
               "artifacts/backend/app/ingestion/text_chunks.py")
spec = importlib.util.spec_from_file_location("text_chunks", module_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
split_text = module.split_text


class SplitTextTests(unittest.TestCase):
    def test_blank_text_has_no_chunks(self):
        self.assertEqual(split_text("\n  \t"), [])

    def test_exact_boundary_does_not_emit_an_overlap_only_chunk(self):
        self.assertEqual(split_text("a b c d", 4, 2), ["a b c d"])

    def test_final_window_retains_overlap_and_new_words(self):
        self.assertEqual(split_text("a b c d e f g", 4, 2), ["a b c d", "c d e f", "e f g"])
        self.assertEqual(split_text("واحد اثنان ثلاثة أربعة خمسة", 3, 1),
                         ["واحد اثنان ثلاثة", "ثلاثة أربعة خمسة"])

    def test_invalid_window_settings_are_rejected(self):
        for size, overlap in [(0, 0), (2, 2), (2, 3), (2, -1)]:
            with self.subTest(size=size, overlap=overlap):
                with self.assertRaises(ValueError):
                    split_text("sample text", size, overlap)
