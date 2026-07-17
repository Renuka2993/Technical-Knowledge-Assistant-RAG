# 🤖 Technical Knowledge Assistant using RAG

A Retrieval-Augmented Generation (RAG) based AI application that answers technical questions from uploaded documents using Large Language Models (LLMs). The system retrieves the most relevant information from a vector database before generating accurate, context-aware responses.

---

## 📌 Project Overview

The Technical Knowledge Assistant enables users to ask questions related to technical documents such as Python and Git guides. Instead of relying solely on an LLM's pre-trained knowledge, the application retrieves relevant document chunks using semantic search and then generates responses based on the retrieved context.

This approach improves response accuracy, reduces hallucinations, and allows the chatbot to answer questions from custom documents.

---

## 🎥 Project Demo

Watch a 3-minute demonstration of the **Technical Knowledge Assistant using RAG**, showcasing the application's workflow, key features, and live question-answering capabilities.

▶️ **Demo Video:** [Project Demo](assets/ProjectDemo.mp4)

## 🚀 Features

* 📄 PDF document ingestion
* ✂️ Intelligent text chunking
* 🔍 Semantic search using vector embeddings
* 🧠 Retrieval-Augmented Generation (RAG)
* 🤖 Llama 3.3 70B (Groq) for response generation
* 💬 Interactive Streamlit chatbot interface
* ⚡ Fast document retrieval using ChromaDB
* 🎯 Context-aware answers from uploaded technical documents

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Frameworks & Libraries

* LangChain
* Streamlit
* ChromaDB
* Hugging Face Embeddings
* Sentence Transformers

### Large Language Model

* Groq API
* Llama 3.3 70B Versatile

### Document Processing

* PyPDF Loader
* Recursive Character Text Splitter

### Other Tools

* Git
* GitHub
* VS Code

---

## 📂 Project Structure

```text
Technical-Knowledge-Assistant-RAG/
│
├── assets/
│   └── style.css
|   |__ ProjectDemo.mp4
│
├── data/
│   └── pdf/
│       ├── Git.pdf
│       └── Python.pdf
│
├── src/
│   ├── __init__.py
│   ├── generation.py
│   ├── retrieval.py
│   ├── test_retrieval.py
│   └── 01_DataIngestion.ipynb
│
├── app.py
├── main.py
├── requirements.txt
├── pyproject.toml
├── README.md
└── .gitignore
```

---

## ⚙️ RAG Workflow

1. Load PDF documents.
2. Extract text from each document.
3. Split text into overlapping chunks.
4. Generate embeddings using Hugging Face Sentence Transformers.
5. Store embeddings in ChromaDB.
6. User submits a question.
7. Retrieve the most relevant chunks.
8. Pass the retrieved context and question to the LLM.
9. Generate and display the final answer.

---

## 🏗️ System Architecture

```text
PDF Documents
      │
      ▼
Document Loader
      │
      ▼
Text Chunking
      │
      ▼
Embeddings
      │
      ▼
ChromaDB
      │
      ▼
Retriever
      │
      ▼
Groq Llama 3.3
      │
      ▼
Generated Answer
```

---

## ▶️ Installation

### Clone the Repository

```bash
git clone https://github.com/Renuka2993/Technical-Knowledge-Assistant-RAG.git
```

### Navigate to the Project

```bash
cd Technical-Knowledge-Assistant-RAG
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file and add:

```env
GROQ_API_KEY=your_api_key_here
```

### Run the Application

```bash
streamlit run app.py
```

---

## 💡 Sample Questions

* What is Git?
* Explain Git branching.
* What is Python?
* What are Python data types?
* Explain object-oriented programming.
* What is version control?
* What is the difference between Git and GitHub?

---

## 📈 Future Enhancements

* Multiple document upload
* Support for DOCX and TXT files
* Chat history
* Voice input
* PDF summarization
* Source citation
* Multi-user authentication
* Cloud deployment

---

## 👩‍💻 Author

**P. Renuka**

**Data Science Intern | AIonOS India Private Limited**

B.Tech in Computer Science and Engineering

Passionate about **Data Science, Artificial Intelligence (AI), Generative AI, Agentic AI, Large Language Models (LLMs), Natural Language Processing (NLP), and Retrieval-Augmented Generation (RAG)**.
---

## ⭐ If you found this project useful

Please consider giving this repository a **Star ⭐**.
