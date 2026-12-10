import streamlit as st

from main import run_pipeline
from core.rag_engine import ask_question

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="VideoRAG AI",
    page_icon="🎥",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.hero {
    text-align:center;
    padding:20px;
}

.hero-title{
    font-size:42px;
    font-weight:700;
}

.hero-sub{
    font-size:18px;
    color:#808080;
}

.metric-box{
    background:#1f2937;
    padding:15px;
    border-radius:12px;
}

.stButton > button{
    width:100%;
    height:3rem;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HERO
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <div class="hero-title">
        🎥 VideoRAG AI Assistant
    </div>

    <div class="hero-sub">
        Transcribe • Summarize • Extract Insights • Chat With Videos
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    language = st.selectbox(
        "Language",
        ["english", "hinglish"]
    )

    st.markdown("---")

    st.markdown("""
### Features

✅ Whisper Transcription

✅ AI Summary

✅ Action Items

✅ Key Decisions

✅ Open Questions

✅ ChromaDB

✅ Groq RAG
""")

# --------------------------------------------------
# INPUT
# --------------------------------------------------

source = st.text_input(
    "🎬 YouTube URL or Local File Path",
    placeholder="https://youtube.com/watch?v=..."
)

analyze = st.button(
    "🚀 Analyze Video",
    type="primary"
)

# --------------------------------------------------
# PROCESSING
# --------------------------------------------------

if analyze:

    if not source:
        st.warning("Please provide a video URL.")
        st.stop()

    status = st.status(
        "Processing Video...",
        expanded=True
    )

    status.write("🎬 Downloading audio...")
    status.write("🎙️ Generating transcript...")
    status.write("📝 Creating summary...")
    status.write("🧠 Building vector database...")

    try:

        result = run_pipeline(
            source=source,
            language=language
        )

        st.session_state["result"] = result

        status.update(
            label="✅ Analysis Complete",
            state="complete"
        )

    except Exception as e:

        status.update(
            label="❌ Failed",
            state="error"
        )

        st.error(str(e))


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

if "result" in st.session_state:

    result = st.session_state["result"]

    st.success("Video Processed Successfully")

    title = result.get("title", "")
    summary = result.get("summary", "")
    transcript = result.get("transcript", "")
    action_items = result.get("action_items", "")
    decisions = result.get("key_decisions", "")
    questions = result.get("open_questions", "")

    # ------------------------------------------
    # TITLE
    # ------------------------------------------

    st.markdown(f"""
# 📌 {title}
""")

    # ------------------------------------------
    # METRICS
    # ------------------------------------------

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Transcript Length",
            f"{len(transcript):,}"
        )

    with c2:
        st.metric(
            "Summary Length",
            f"{len(summary):,}"
        )

    with c3:
        st.metric(
            "Questions Found",
            str(len(str(questions).split("\n")))
        )

    # ------------------------------------------
    # TABS
    # ------------------------------------------

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📄 Summary",
            "📜 Transcript",
            "📊 Insights",
            "💬 Chat"
        ]
    )

    # ------------------------------------------
    # SUMMARY
    # ------------------------------------------

    with tab1:

        st.subheader("Executive Summary")

        st.write(summary)

        st.download_button(
            "⬇ Download Summary",
            summary,
            file_name="summary.txt"
        )

    # ------------------------------------------
    # TRANSCRIPT
    # ------------------------------------------

    with tab2:

        search_text = st.text_input(
            "🔍 Search Transcript"
        )

        if search_text:

            filtered = "\n".join(
                [
                    line
                    for line in transcript.split(".")
                    if search_text.lower() in line.lower()
                ]
            )

            st.write(filtered)

        else:

            st.text_area(
                "",
                transcript,
                height=400
            )

        st.download_button(
            "⬇ Download Transcript",
            transcript,
            file_name="transcript.txt"
        )

    # ------------------------------------------
    # INSIGHTS
    # ------------------------------------------

    with tab3:

        c1, c2 = st.columns(2)

        with c1:

            st.subheader("✅ Action Items")

            st.write(action_items)

        with c2:

            st.subheader("🔑 Key Decisions")

            st.write(decisions)

        st.subheader("❓ Open Questions")

        st.write(questions)

    # ------------------------------------------
    # CHAT
    # ------------------------------------------

    with tab4:

        st.subheader("Chat With Video")

        user_query = st.chat_input(
            "Ask a question about the video..."
        )

        if user_query:

            with st.chat_message("user"):
                st.write(user_query)

            with st.spinner("Thinking..."):

                answer = ask_question(
                    result["rag_chain"],
                    user_query
                )

            with st.chat_message("assistant"):
                st.write(answer)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Built with Whisper • LangChain • ChromaDB • Groq • Streamlit"
) 