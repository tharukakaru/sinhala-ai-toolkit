import unittest
from sinhala_processor import SinhalaProcessor


class TestSinhalaProcessor(unittest.TestCase):

    def setUp(self):
        self.processor = SinhalaProcessor()

    def test_normalization(self):
        self.assertEqual(
            self.processor.normalize("Hello   world"),
            "Hello world"
        )

    def test_sinhala_detection(self):
        self.assertEqual(
            self.processor.detect_language("සිංහල භාෂාව"),
            "Sinhala"
        )

    def test_english_detection(self):
        self.assertEqual(
            self.processor.detect_language("Hello world"),
            "Other"
        )

    def test_tokenization(self):
        self.assertEqual(
            self.processor.tokenize("ආයුබෝවන් ලෝකය"),
            ["ආයුබෝවන්", "ලෝකය"]
        )

    def test_empty_input(self):
        self.assertEqual(
            self.processor.analyze("")["words"], 0
        )

    def test_statistics(self):
        result = self.processor.analyze("one two two")
        self.assertEqual(result["words"], 3)
        self.assertEqual(result["unique_words"], 2)


if __name__ == "__main__":
    unittest.main()
