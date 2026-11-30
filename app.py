import html
import streamlit as st

st.set_page_config(page_title="Cosmic Summarizer", page_icon="🪐", layout="centered")

SAMPLE = (
    "The city council voted on Tuesday to approve a new public transport plan that will "
    "add twelve bus routes and extend metro service to the eastern suburbs. Officials said "
    "the project will cost about 400 million dollars and should be completed within four "
    "years. Supporters argued that it will cut commute times and reduce traffic, while "
    "critics raised concerns about the cost and the disruption caused by construction. The "
    "mayor said the council will publish a detailed timeline next month and hold public "
    "meetings in each affected neighborhood to collect feedback from residents."
)

st.markdown(
    """
<style>
@import url("https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&display=swap");

.stApp {
  background-color: #04050f;
  background-image:
    radial-gradient(circle at 40px calc(100% - 40px), #ff9a8b 0, #c04df9 110px, #3a1c71 210px, transparent 212px),
    radial-gradient(circle at calc(100% - 20px) 90px, #9be7ff 0, #3a7bd5 50px, #0b1f4d 85px, transparent 87px),
    radial-gradient(1.5px 1.5px at 20px 30px, #fff, transparent),
    radial-gradient(1px 1px at 90px 140px, #fff, transparent),
    radial-gradient(1.5px 1.5px at 160px 70px, #cbd5ff, transparent),
    radial-gradient(1px 1px at 230px 200px, #fff, transparent),
    radial-gradient(1px 1px at 60px 220px, #ffd6f5, transparent),
    radial-gradient(ellipse at 15% 10%, rgba(94,53,177,.55), transparent 55%),
    radial-gradient(ellipse at 85% 75%, rgba(14,90,160,.5), transparent 55%);
  background-repeat: no-repeat, no-repeat, repeat, repeat, repeat, repeat, repeat, no-repeat, no-repeat;
  background-size: 100% 100%, 100% 100%, 260px 260px, 260px 260px, 260px 260px, 260px 260px, 260px 260px, 100% 100%, 100% 100%;
  background-attachment: fixed;
  color: #e9e7ff;
}
[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }

.block-container, [data-testid="stMainBlockContainer"] {
  max-width: 760px;
  background: rgba(16, 14, 40, 0.6);
  backdrop-filter: blur(14px);
  border: 1px solid rgba(160, 140, 255, 0.28);
  border-radius: 22px;
  box-shadow: 0 0 70px rgba(124, 92, 255, 0.18);
  padding: 2rem 2rem 2.5rem !important;
  margin-top: 1.5rem;
}

.hero { text-align: center; margin-bottom: 1rem; }
.badge {
  display: inline-block; padding: 6px 14px; border-radius: 999px; font-size: .8rem;
  background: rgba(124, 92, 255, .18); border: 1px solid rgba(160, 140, 255, .35);
}
.cosmic {
  font-family: Orbitron, system-ui, sans-serif; font-weight: 800; letter-spacing: 2px;
  font-size: 2.6rem; margin: 14px 0 6px;
  background: linear-gradient(90deg, #8ec5ff, #c084fc, #ff8fb1);
  -webkit-background-clip: text; background-clip: text; color: transparent;
}
.hero p { color: #b9b5e6; margin: 0; }

.stTextArea textarea {
  background: rgba(5, 5, 20, .6); color: #f1efff; border-radius: 14px;
  border: 1px solid rgba(160, 140, 255, .3);
}
.stTextArea label p, .stSlider label p { color: #e9e7ff; font-weight: 600; }

.stButton > button {
  width: 100%; border: 0; border-radius: 14px; padding: .7rem; font-weight: 700; color: #fff;
  background: linear-gradient(90deg, #6d5dfc, #c04df9, #ff6fa5);
  box-shadow: 0 0 28px rgba(192, 77, 249, .45);
}
.stButton > button:hover { color: #fff; box-shadow: 0 0 40px rgba(192, 77, 249, .75); }

.summary-box {
  margin-top: 1rem; padding: 1.1rem 1.2rem; border-radius: 16px;
  background: rgba(124, 92, 255, .12); border: 1px solid rgba(160, 140, 255, .3);
}
.summary-box h3 { margin: 0 0 .5rem; font-size: 1.05rem; }
.summary-box p { margin: 0 0 .8rem; line-height: 1.75; font-size: 1.05rem; color: #f5f3ff; }
.stats span {
  display: inline-block; margin: 0 8px 6px 0; padding: 4px 12px; border-radius: 999px;
  font-size: .85rem; color: #c9c5f0; background: rgba(124, 92, 255, .15);
  border: 1px solid rgba(160, 140, 255, .28);
}
.foot { text-align: center; color: #8e8ab8; font-size: .85rem; margin-top: 1.2rem; }
</style>

<div class="hero">
  <span class="badge">🪐 Fine-tuned T5 transformer · NLP</span>
  <h1 class="cosmic">Cosmic Summarizer</h1>
  <p>Drop in a long article. Get the essence back at light speed.</p>
</div>
""",
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner="Loading the model (first visit can take a minute)...")
def load_summarizer():
    from src.predict import summarize
    return summarize


summarize = load_summarizer()

if "text" not in st.session_state:
    st.session_state.text = ""

if st.button("Try sample article"):
    st.session_state.text = SAMPLE

text = st.text_area("🌌 Your transmission", key="text", height=220,
                    placeholder="Paste at least 50 words of a news article...")
length = st.slider("Summary length (max tokens)", 40, 200, 100)
words = len(text.split())
st.caption(f"{words} words" + ("  (minimum 50)" if words < 50 else ""))

if st.button("🚀 Launch summary"):
    if words < 50:
        st.warning("Please enter at least 50 words.")
    else:
        with st.spinner("Scanning the cosmos..."):
            summary = summarize(text, max_len=length)
        out_words = len(summary.split())
        reduced = max(0, round((1 - out_words / words) * 100))
        st.markdown(
            f"""
<div class="summary-box">
  <h3>✨ Summary</h3>
  <p>{html.escape(summary)}</p>
  <div class="stats">
    <span>📄 {words} words in</span>
    <span>✂️ {out_words} words out</span>
    <span>📉 {reduced}% shorter</span>
  </div>
</div>
""",
            unsafe_allow_html=True,
        )

st.markdown('<div class="foot">Built with Streamlit · Hugging Face Transformers · T5</div>',
            unsafe_allow_html=True)