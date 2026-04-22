# 💬 RAG-Based Customer Support Assistant

## 📌 Overview

This project implements a **Retrieval-Augmented Generation (RAG)** based customer support assistant that answers user queries using a **PDF knowledge base**.

The system retrieves relevant information from the document and generates **accurate, context-based responses**, avoiding hallucinated answers.

---

## 🎯 Features

- 📄 Answers strictly from provided document (no guessing)
- 🔍 Simple retrieval-based search mechanism
- ⚡ Fast and lightweight (no heavy API dependency)
- 🧠 Context-aware responses
- 🖥️ Easy-to-use CLI interface
- 🔁 Extendable to real LLMs (OpenAI, Groq, etc.)

---

## 🧠 How It Works

1. PDF is loaded and processed
2. Text is split into smaller chunks
3. Relevant content is retrieved based on user query
4. Best matching sentence is returned as answer

---

## 🏗️ Project Structure

```plaintext
project/
│
├── data/
│   └── sample.pdf
│
├── src/
│   ├── loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── llm.py
│   └── hitl.py
│
├── docs/
│   ├── HLD_RAG_Assistant.pdf
│   ├── LLD_RAG_Assistant.pdf
│   └── Testing_RAG_Assistant.pdf
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd project
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python main.py
```

---

## 💡 Example Queries

Try these in the terminal:

- What is the refund policy?
- How to contact support?
- What are the working hours?
- Tell me about returns

---

## 🧪 Testing

The system has been tested with:

- Valid queries → correct responses
- Invalid queries → "I don't know"
- Edge cases → handled gracefully

---

## 🛠️ Tech Stack

- Python
- LangChain (conceptual usage)
- ChromaDB (vector storage)
- PDF Processing (PyPDFLoader)

---

## ⚠️ Limitations

- Uses simplified retrieval logic (not full semantic search)
- No real-time learning
- Basic rule-based answer generation

---

## 🚀 Future Enhancements

- Integrate real LLMs (OpenAI / Groq / Gemini)
- Improve semantic retrieval with embeddings
- Add web interface (Streamlit / React)
- Support multiple documents
- Add conversational memory

---

## 📄 Documentation

- 📘 High-Level Design (HLD)
- 📗 Low-Level Design (LLD)
- 🧪 Testing Documentation

All documents are available in the `/docs` folder.

---

## 🏁 Conclusion

This project demonstrates a working **RAG pipeline** capable of delivering **reliable, document-grounded answers**, making it suitable for real-world customer support applications.

---
