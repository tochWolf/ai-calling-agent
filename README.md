# AI Calling Agent

An AI-powered voice assistant built with **Python** and **FastAPI** that enables real-time conversations using **LLMs**, **Speech-to-Text (STT)**, **Text-to-Speech (TTS)**, and **RAG**. It can automate customer support, appointment booking, and lead qualification.

## 🚀 Features

* Real-time STT & TTS
* LLM integration (OpenAI/Gemini/Ollama)
* RAG with LangChain & FAISS
* Conversation memory
* FastAPI REST APIs & WebSockets
* Knowledge base support (PDF, DOCX, TXT)
* Docker support

## 🛠 Tech Stack

* **Backend:** Python, FastAPI
* **AI:** OpenAI, Gemini, Ollama
* **RAG:** LangChain, FAISS
* **Speech:** Whisper, ElevenLabs
* **Database:** PostgreSQL, SQLAlchemy
* **Deployment:** Docker

## ⚙️ Installation

```bash
git clone https://github.com/username/ai-calling-agent.git
cd ai-calling-agent

python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/Mac

pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENAI_API_KEY=
GEMINI_API_KEY=
ELEVENLABS_API_KEY=
DATABASE_URL=
SECRET_KEY=
```

Run the application:

```bash
uvicorn app.main:app --reload
```

* API: `http://localhost:8000`
* Docs: `http://localhost:8000/docs`

## 🔄 Workflow

**Voice → STT → RAG → LLM → TTS → Voice Response**

## 📌 Skills

Python, FastAPI, REST APIs, WebSockets, Generative AI, LLMs, LangChain, FAISS, RAG, PostgreSQL, Docker.

## 👨‍💻 Author

**Toshik Choudhary**
B.Tech – Artificial Intelligence & Machine Learning

