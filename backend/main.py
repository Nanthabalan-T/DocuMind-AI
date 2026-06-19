from fastapi import FastAPI
from pydantic import BaseModel
from rag_pipeline import get_answer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import sqlite3

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# HTML Frontend Support
app.mount(
    "/frontend",
    StaticFiles(directory="../frontend_backup"),
    name="frontend"
)

class QuestionRequest(BaseModel):
    question: str

# HTML Frontend Home Page
@app.get("/")
def home():
    return FileResponse("../frontend_backup/index.html")

# Analytics API
@app.get("/analytics")
def analytics():

    conn = sqlite3.connect("queries.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM query_logs")
    total_queries = cursor.fetchone()[0]

    cursor.execute("""
    SELECT question, timestamp
    FROM query_logs
    ORDER BY id DESC
    LIMIT 1
    """)

    latest = cursor.fetchone()

    conn.close()

    return {
        "total_queries": total_queries,
        "latest_question": latest[0] if latest else "",
        "timestamp": latest[1] if latest else ""
    }

# Ask API
@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question

    result = get_answer(question)

    return {
        "question": question,
        "answer": result["answer"],
        "sources": result["sources"]
    }