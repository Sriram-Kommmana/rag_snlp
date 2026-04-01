# RAG for Node.js Technical Documentation

## Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system over **Node.js technical documentation**.

It allows users to ask questions about Node.js, and the system retrieves relevant documentation and generates accurate, context-aware answers using a Large Language Model (LLM).

---

## What is RAG?

Retrieval-Augmented Generation (RAG) is a technique that combines:

- **Retrieval** → Fetch relevant documents from a knowledge base  
- **Generation** → Use an LLM to generate answers based on retrieved context  

This approach reduces hallucination and ensures answers are grounded in real documentation.

---

## Tech Stack

- **Python**
- **LangChain**
- **FAISS (Vector Database)**
- **Sentence Transformers (Embeddings)**
- **Google Gemini API (LLM)**
- **Node.js Documentation Dataset**

---

## Project Structure

```

rag_snlp/
│
├── data/
│   └── raw/
│       └── node_docs/        # Node.js markdown documentation
│
├── vectorstore/              # FAISS index (generated)
│
├── src/
│   ├── ingest.py             # Data ingestion & embedding
│   ├── rag_pipeline.py       # Retrieval + LLM pipeline
│
├── app.py                    # CLI application
├── requirements.txt
├── .env
└── README.md

````

---

##  Dataset

The dataset is extracted from the official Node.js documentation:

- Source: `/doc/api/*.md`
- Includes modules such as:
  - fs
  - http
  - stream
  - crypto
  - child_process

---

## Workflow

1. **Load Documents**  
   Markdown files are loaded from the dataset.

2. **Chunking**  
   Documents are split into smaller chunks.

3. **Embedding**  
   Each chunk is converted into vector embeddings using Sentence Transformers.

4. **Storage**  
   Embeddings are stored in a FAISS vector database.

5. **Query Processing**  
   - User query is embedded  
   - Top-k relevant chunks are retrieved  

6. **Answer Generation**  
   Gemini LLM generates answers using the retrieved context.

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd rag_snlp
````

---

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Set API Key

Create a `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

---

### 5. Prepare Dataset

Ensure Node.js documentation is placed in:

```
data/raw/node_docs/
```

---

### 6. Run Ingestion

```bash
python src/ingest.py
```

This will:

* Generate embeddings
* Create FAISS vector database

---

### 7. Run Application

```bash
python app.py
```

---

##  Example Queries

* What is fs module?
* How to create HTTP server in Node.js?
* Explain streams in Node.js
* Difference between fs.readFile and fs.readFileSync

---

##  Features

* Context-aware answers grounded in documentation
* Supports technical queries and code explanations
* CLI-based interactive system
* Uses real-world Node.js dataset

---

##  Performance Optimization

* Models are loaded once to reduce latency
* Efficient FAISS-based retrieval
* Optimized chunk size and overlap

---

##  Limitations

* Answers limited to available documentation
* Cannot answer unrelated topics
* Dependent on retrieval quality

---

##  Future Improvements

* Web UI (Streamlit / React)
* Source citation display
* Multi-document support
* Evaluation metrics (Precision, Recall)
* Response caching for faster performance

---