# DocuMind AI

## Overview

DocuMind AI is a Retrieval-Augmented Generation (RAG) based Question Answering System that allows users to ask questions from PDF documents and receive accurate, context-aware answers. The system uses Sentence Transformers for embeddings, FAISS for vector search, Groq LLM for answer generation, FastAPI as the backend, and Streamlit/HTML as the frontend.

---

## Features

* PDF Text Extraction
* Text Chunking
* Sentence Transformer Embeddings
* FAISS Vector Database
* Retrieval-Augmented Generation (RAG)
* Groq LLM Integration
* FastAPI Backend
* Streamlit Frontend
* HTML/CSS/JavaScript Frontend
* SQLite Query Logging
* Analytics Dashboard
* Swagger API Documentation
* Source Chunk Display

---

## Project Structure

DOCUMIND_AI

├── backend

│ ├── analytics.py

│ ├── chunking.py

│ ├── database.py

│ ├── embeddings.py

│ ├── faiss_store.py

│ ├── generate_answer.py

│ ├── main.py

│ ├── pdf_reader.py

│ ├── queries.db

│ ├── rag_pipeline.py

│ └── view_logs.py

├── data

│ └── AWS Customer Agreement.pdf

├── frontend_backup

│ ├── index.html

│ ├── style.css

│ └── script.js

├── reports

├── vector_store

├── streamlit_app.py

├── requirements.txt

├── README.md

└── .env

---

## Technologies Used

* Python
* FastAPI
* Streamlit
* FAISS
* Sentence Transformers
* Groq API
* SQLite
* PyPDF
* NumPy

---

## API Endpoints

### GET /

Returns the DocuMind AI homepage.

### GET /analytics

Returns:

* Total Queries
* Latest Question
* Timestamp

### POST /ask

Accepts a user question and returns:

* Question
* Answer
* Source Chunks

Example Request:

{
"question": "What are AWS payment terms?"
}

---

## Installation

### Clone Project

git clone <repository_url>

cd DOCUMIND_AI

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

---

## Environment Variables

Create a `.env` file in the project root directory and add:

GROQ_API_KEY=your_groq_api_key_here

---

## Run FastAPI Backend

cd backend

python -m uvicorn main:app --reload

Backend URL:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

---

## Run Streamlit Frontend

From the project root directory:

streamlit run streamlit_app.py

Frontend URL:

http://localhost:8501

---

## Workflow

1. Read PDF document
2. Extract text
3. Split text into chunks
4. Generate embeddings
5. Store embeddings in FAISS
6. Retrieve relevant chunks
7. Generate answer using Groq LLM
8. Display answer and source chunks
9. Store query logs in SQLite

---

## Sample Question

What are AWS payment terms?

---

## Future Enhancements

* Multiple PDF Support
* PDF Upload Feature
* User Authentication
* Chat History
* Cloud Deployment
* Advanced Analytics Dashboard

---

## Author

Nanthabalan 
M.Sc Artificial Intelligence
👍