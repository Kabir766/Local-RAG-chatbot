# 🍽️ Local AI Agent — Restaurant Review Chatbot

> A locally-running RAG-powered chatbot that lets you query restaurant reviews using natural language. No cloud APIs. No data leaving your machine.

---

## 📸 Demo

> **Terminal in action:**

![CLI Demo](<img width="1032" height="307" alt="Screenshot 2026-06-09 221436" src="https://github.com/user-attachments/assets/880c895b-8896-4fbe-95c0-98e8a27177a2" />
)

> _Ask questions like: "What do people say about the pasta?" or "Which dishes get the most complaints?"_

---

## 🧠 How It Works

```
User Query
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│                     LangChain Pipeline                  │
│                                                         │
│  Query ──► mxbai-embed-large ──► ChromaDB Vector Search │
│                                        │                │
│                                        ▼                │
│                              Top-K Relevant Reviews     │
│                                        │                │
│                                        ▼                │
│                            Llama 3.2 (local via Ollama) │
│                                        │                │
│                                        ▼                │
│                                  Final Answer           │
└─────────────────────────────────────────────────────────┘
```

The system loads restaurant reviews from a CSV (via **Pandas**), embeds them using **mxbai-embed-large**, stores them in a **ChromaDB** vector database, and answers queries using **Llama 3.2** running locally through **Ollama** — all orchestrated by **LangChain**.

---

## ✨ Features

- 🔍 Semantic search over restaurant reviews using vector embeddings
- 🤖 Fully local LLM — no OpenAI key, no internet required
- 📊 CSV-based review ingestion powered by Pandas
- 🗃️ Persistent vector store with ChromaDB
- ⚡ Fast retrieval with `mxbai-embed-large` embeddings
- 💬 Simple CLI interface — just run and ask

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | `llama3.2` via Ollama |
| Embeddings | `mxbai-embed-large` via Ollama |
| Vector Store | ChromaDB |
| Orchestration | LangChain |
| Data Processing | Pandas |
| Language | Python 3.10+ |

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/local-ai-agent.git
cd local-ai-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install langchain langchain-community chromadb pandas ollama
```

### 4. Pull required Ollama models

Make sure [Ollama](https://ollama.com) is installed and running, then pull the models:

```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

---

## 🚀 Usage

```bash
python main.py
```

You'll see a prompt like:

```
------------------------------
Ask your question (q to quit):
```

Type any question about the restaurant reviews. Type `q` to exit.

**Example queries:**
- _"What are the most common complaints?"_
- _"Which dishes do customers love the most?"_
- _"Are there any reviews about service quality?"_

---

## 📁 Project Structure

```
local-ai-agent/
│
├── main.py              # Entry point — CLI loop
├── ingest.py            # Load & embed reviews into ChromaDB
├── retriever.py         # Query the vector store
├── data/
│   └── reviews.csv      # Restaurant review dataset
├── requirements.txt
└── README.md
```

---

## ⚙️ Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running locally
- `llama3.2` and `mxbai-embed-large` models pulled via Ollama

---

## 📋 requirements.txt

```
langchain
langchain-community
chromadb
pandas
ollama
```

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](LICENSE)

---

<p align="center">Built with 🦙 Llama 3.2 · ChromaDB · LangChain · Running 100% locally</p>
