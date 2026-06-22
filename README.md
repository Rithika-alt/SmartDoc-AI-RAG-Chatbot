# 🤖 SmartDoc AI - RAG Document Question Answering Chatbot

SmartDoc AI is an intelligent document-based chatbot that allows users to upload documents and ask questions using **Retrieval Augmented Generation (RAG)**.

The system extracts information from uploaded documents, converts it into vector embeddings, retrieves relevant content, and generates accurate AI-powered answers based on the document context.

---

## 🚀 Features

### 📄 Document Intelligence
- Upload PDF documents
- Extract text automatically
- Split documents into meaningful chunks
- Generate embeddings
- Store documents in vector database

### 💬 AI Chat Interface
- Chat with your uploaded documents
- Ask natural language questions
- Get context-aware answers
- Real-time response generation

### 🧠 RAG Pipeline
- Retrieval Augmented Generation architecture
- Semantic search using embeddings
- Context-based AI responses
- Reduces hallucination by using document knowledge

### 🔍 Smart Search
- Vector similarity search
- Finds most relevant document sections
- Handles large documents efficiently

### 🎨 Modern UI
- React-based frontend
- ChatGPT-style interface
- Upload and chat in one place

### 🔒 Privacy Focused
- Documents processed locally
- Supports local LLM models using Ollama
- No external storage required

---

# 🏗️ System Architecture

```

```
            User
             |
             v
    React Chat Interface
             |
             v
         FastAPI
             |
   --------------------
   |                  |
   v                  v
```

PDF Upload          Chat Query
|                  |
v                  |
Document Loader          |
|                  |
v                  |
Text Chunking            |
|                  |
v                  |
Embedding Model           |
|                  |
v                  |
ChromaDB  <-------------
|
v
Retriever
|
v
Llama / Gemini / GPT
|
v
AI Generated Answer

```

---

# 🛠️ Tech Stack

## Frontend

- React.js
- Axios
- CSS

## Backend

- FastAPI
- Python

## AI / ML

- LangChain
- HuggingFace Embeddings
- Ollama Llama 3.1

## Vector Database

- ChromaDB

## Document Processing

- PyPDF

---

# 📂 Project Structure

```

SmartDoc-AI
│
├── backend
│   │
│   ├── app.py
│   ├── requirements.txt
│   │
│   └── rag
│       ├── **init**.py
│       ├── loader.py
│       ├── vector.py
│       └── chatbot.py
│
├── frontend
│   │
│   ├── src
│   │   ├── App.jsx
│   │   ├── Chat.jsx
│   │   ├── Upload.jsx
│   │   ├── style.css
│   │   └── index.css
│   │
│   └── package.json
│
├── README.md
└── .gitignore

````

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/SmartDoc-AI-RAG-Chatbot.git

cd SmartDoc-AI-RAG-Chatbot
````

---

# 🔥 Backend Setup

Go to backend:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🤖 Setup Ollama (Local LLM)

Download Ollama:

[https://ollama.com/download](https://ollama.com/download)

Pull Llama model:

```bash
ollama pull llama3.1
```

Test:

```bash
ollama run llama3.1
```

---

# ▶️ Run Backend

Inside backend:

```bash
uvicorn app:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🌐 Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install packages:

```bash
npm install
```

Run React:

```bash
npm start
```

Frontend:

```
http://localhost:3000
```

---

# 🧪 Usage

1. Open SmartDoc AI

2. Upload a PDF document

Example:

```
Machine Learning Notes.pdf
```

3. Ask questions:

Example:

```
What is supervised learning?
```

4. AI retrieves the relevant information and generates the answer.

---

# 🔄 How RAG Works

## Step 1: Document Upload

PDF:

```
Machine Learning.pdf
```

is uploaded.

---

## Step 2: Text Extraction

PDF text:

```
Machine learning is a branch of AI...
```

---

## Step 3: Chunking

Text becomes:

```
Chunk 1
Chunk 2
Chunk 3
```

---

## Step 4: Embeddings

Each chunk is converted into vectors:

```
[0.234,0.563,0.892...]
```

---

## Step 5: Vector Search

Question:

```
What is ML?
```

finds the closest chunks.

---

## Step 6: AI Generation

LLM creates the final answer using retrieved context.

---

# 🔮 Future Enhancements

* Multiple document support
* Chat history
* User authentication
* Voice input/output
* AI-generated quizzes
* Document summarization
* Citation with page numbers
* Study mode
* Multi-language support
* Deployment with Docker

---

# 👩‍💻 Author

**Rithika Rajavel**

SmartDoc AI - RAG Based Document Assistant

---

