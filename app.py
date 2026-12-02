import streamlit as st
from sinhala_processor import SinhalaProcessor
from sinhala_ai import SinhalaAI

st.set_page_config(
    page_title="Sinhala AI Toolkit",
    layout="wide"
)

st.title("Sinhala AI Toolkit")
st.caption("Sinhala NLP and experimental local language AI")

processor = SinhalaProcessor()

mode = st.sidebar.radio(
    "Operation",
    [
        "Text Analysis",
        "Sinhala to English",
        "English to Sinhala",
        "Summarization"
    ]
)

text = st.text_area(
    "Enter text",
    "සිංහල භාෂාව ශ්‍රී ලංකාවේ භාවිතා වන භාෂාවකි.",
    height=200
)

if st.button("Process Text", type="primary"):
    if not text.strip():
        st.warning("Enter some text.")
    else:
        try:
            if mode == "Text Analysis":
                result = processor.analyze(text)

                c1, c2, c3 = st.columns(3)

                c1.metric("Language", result["language"])
                c2.metric("Words", result["words"])
                c3.metric("Unique Words", result["unique_words"])

                st.subheader("Normalized Text")
                st.write(processor.normalize(text))

                st.subheader("Text Statistics")
                st.json(result)

            else:
                ai = SinhalaAI()

                with st.spinner("Processing locally..."):
                    if mode == "Sinhala to English":
                        result = ai.translate_to_english(text)
                    elif mode == "English to Sinhala":
                        result = ai.translate_to_sinhala(text)
                    else:
                        result = ai.summarize(text)

                st.subheader("AI Output")
                st.write(result)

                st.caption(
                    "Experimental output. Translation accuracy is not guaranteed."
                )

        except Exception as exc:
            st.error(str(exc))
