import re
import unicodedata
from collections import Counter


class SinhalaProcessor:

    def normalize(self, text):
        text = unicodedata.normalize("NFC", text)
        return re.sub(r"\s+", " ", text).strip()

    def tokenize(self, text):
        text = self.normalize(text)
        return [
            token for token in re.split(
                r"[\s.,!?;:()\[\]{}]+", text
            )
            if token
        ]

    def sinhala_ratio(self, text):
        letters = [c for c in text if c.isalpha()]

        if not letters:
            return 0.0

        count = sum(
            "\u0D80" <= c <= "\u0DFF"
            for c in letters
        )

        return round(count / len(letters), 4)

    def detect_language(self, text):
        ratio = self.sinhala_ratio(text)

        if ratio >= 0.8:
            return "Sinhala"

        if ratio > 0:
            return "Mixed"

        return "Other"

    def analyze(self, text):
        normalized = self.normalize(text)
        tokens = self.tokenize(text)

        return {
            "language": self.detect_language(text),
            "sinhala_ratio": self.sinhala_ratio(text),
            "characters": len(normalized),
            "words": len(tokens),
            "unique_words": len(set(tokens)),
            "frequent_words": Counter(tokens).most_common(10)
        }
