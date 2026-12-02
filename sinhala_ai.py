import json
from urllib.request import Request, urlopen


class SinhalaAI:
    def __init__(self, model="qwen2.5:1.5b"):
        self.model = model

    def generate(self, instruction, text):
        if not text.strip():
            raise ValueError("Text cannot be empty")

        request = Request(
            "http://127.0.0.1:11434/api/generate",
            data=json.dumps({
                "model": self.model,
                "prompt": f"{instruction}\n\nText:\n{text}",
                "stream": False,
                "options": {"temperature": 0.1}
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )

        with urlopen(request, timeout=180) as response:
            return json.loads(response.read())["response"]

    def translate_to_english(self, text):
        return self.generate(
            "Translate the following Sinhala text into English.",
            text
        )

    def translate_to_sinhala(self, text):
        return self.generate(
            "Translate the following English text into Sinhala.",
            text
        )

    def summarize(self, text):
        return self.generate(
            "Provide a concise summary in the original language.",
            text
        )
