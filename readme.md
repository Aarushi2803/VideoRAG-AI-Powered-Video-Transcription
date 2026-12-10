# 🎥 VideoRAG - AI Powered Video Transcription & Q&A System

Transform YouTube videos into searchable knowledge using Whisper, ChromaDB, and Groq-powered RAG.

---

## 🚀 Features

- 🎬 Extract audio from videos
- 🎙️ Speech-to-text using groq Whisper
- 📝 AI-generated summaries
- 📌 Automatic title generation
- ✅ Action item extraction
- 🔑 Key decision extraction
- ❓ Open question detection
- 🧠 Vector embeddings with HuggingFace
- 📚 ChromaDB vector storage
- 💬 Chat with videos using RAG
- ⚡ Groq LLM integration

---

## 🏗️ Architecture

```text
Video
      │
      ▼
Audio Extraction
      │
      ▼
Whisper Transcription
      │
      ▼
Transcript
      │
      ├─────────► Summary Generation
      │
      ├─────────► Action Items
      │
      ├─────────► Key Decisions
      │
      └─────────► Open Questions
      │
      ▼
Text Chunking
      │
      ▼
Embedding Generation
      │
      ▼
ChromaDB Vector Database
      │
      ▼
Retriever
      │
      ▼
Groq LLM
      │
      ▼
Question Answering
```

---

## 📂 Project Structure

```text
VideoRAG-AI-Powered-Video-Transcription/
│
├── core/
│   ├── transcribe.py
│   ├── summarizer.py
│   ├── extractor.py
│   ├── rag_engine.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── vector_db/
│
├── main.py
├── requirements.txt
└── README.md
```
├── core/
│   ├── transcribe.py
│   ├── summarizer.py
│   ├── extractor.py
│   ├── rag_engine.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── vector_db/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

### AI & NLP
- OpenAI Whisper
- Groq LLM
- LangChain

### Vector Database
- ChromaDB

### Embeddings
- HuggingFace Embeddings
- all-MiniLM-L6-v2

### Audio Processing
- yt-dlp
- FFmpeg
- PyDub

### Programming Language
- Python

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Aarushi2803/VideoRAG-AI-Powered-Video-Transcription.git
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
SARVAM_API_KEY=your_sarvam_api_key
WHISPER_MODEL_API= 
SARVAM_STT_MODEL= 
```

---

## ▶️ Usage

Run:

```bash
python main.py
```

Input:

```text
Enter YouTube URL or local file path:
https://youtube.com/watch?v=xxxx

Language:
english
```

---

## 📋 Sample Output

### Generated Title

```text
Aditya Birla Group Success Story
```

### Summary

```text
• Discussed the growth of Aditya Birla Group.
• Covered leadership strategies.
• Explained diversification across industries.
```

### Action Items

```text
- Focus on long-term business thinking
- Improve operational efficiency
```

### Questions

```text
- How did the group scale globally?
- What were the key expansion decisions?
```

---

## 💬 RAG Question Answering

Example:

```text
You: What businesses are part of Aditya Birla Group?

Assistant:
The transcript mentions cement, paints,
insurance, textiles, aluminium recycling,
and financial services.
```

---

## 🎯 Problem Statement

Long videos contain valuable information, but extracting specific insights manually is time-consuming.

---

## 💡 Solution

VideoRAG automatically transcribes videos, generates structured insights, stores knowledge in a vector database, and enables conversational querying through Retrieval-Augmented Generation (RAG).

---

## 📈 Future Improvements

- Streamlit UI
- PDF export
- Multi-language support
- Speaker diarization
- Video timestamp citations
- Cloud deployment

---

## 👨‍💻 Author

**Aarushi Mandloi**

AI Engineering | Machine Learning | Generative AI 