# Sinhala AI Toolkit

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Sinhala](https://img.shields.io/badge/Language-Sinhala-orange)
![Ollama](https://img.shields.io/badge/AI-Ollama-black)
![CI](https://github.com/tharukakaru/sinhala-ai-toolkit/actions/workflows/ci.yml/badge.svg)

An experimental Sinhala natural language processing toolkit
with local AI language utilities.

## Features

- Unicode NFC text normalization
- Basic Sinhala tokenization
- Script-based language detection
- Sinhala character ratio
- Word frequency analysis
- Text statistics
- Experimental Sinhala-English translation
- Local AI summarization
- Interactive Streamlit dashboard
- Six automated unit tests
- GitHub Actions CI

## Installation

```bash
pip install -r requirements.txt
ollama pull qwen2.5:1.5b
```

Install and start Ollama separately for generative features.

## Run

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

## Testing

```bash
python -m unittest discover -v
```

## Limitations

- Experimental Sinhala NLP prototype.
- Tokenization uses basic rules rather than linguistic models.
- Language detection is based on Unicode script.
- Qwen translation and summarization quality are not validated.
- This project does not contain a custom-trained Sinhala model.

## Roadmap

- Sinhala-specific transformer models
- Sinhala speech recognition
- Sinhala neural text-to-speech
- Named entity recognition
- Sentiment analysis
- Language-specific evaluation datasets
