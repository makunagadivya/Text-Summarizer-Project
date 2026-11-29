import streamlit as st
from src.predict import summarize

st.set_page_config(page_title="Text Summarizer")
st.title("Text Summarizer")

text = st.text_area("Paste your text here", height=300)
length = st.slider("Maximum summary length (tokens)", 40, 200, 100)

if st.button("Summarize"):
    if len(text.split()) < 50:
        st.warning("Please enter at least 50 words.")
    else:
        with st.spinner("Summarizing..."):
            st.success(summarize(text, max_len=length))