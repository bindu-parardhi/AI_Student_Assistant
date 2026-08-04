import os
from dotenv import load_dotenv
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models
import schemas
from database import engine, SessionLocal
from google import genai
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from fastapi import Query
from sentence_transformers import SentenceTransformer, util

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.vectorstores import Chroma



# model = SentenceTransformer("all-MiniLM-L6-v2")


app = FastAPI()  #api create


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# Create Database Tables  after run .db file create
models.Base.metadata.create_all(bind=engine)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database Session
def get_db():
    db = SessionLocal()   #database connection open start 
    try:
        yield db
    finally:
        db.close()


# Home API
@app.get("/")
def home():
    return {"message": "Welcome to Student CRUD API"}


# CREATE (POST)
@app.post("/student")
def create_student(student: schemas.Student, db: Session = Depends(get_db)):

    new_student = models.Student(
        id=student.id,
        name=student.name,
        age=student.age,
        city=student.city,
    )

    db.add(new_student) #new record add
    db.commit()   #data stores in database 
    db.refresh(new_student)

    return {
        "message": "Student Added Successfully",
        "student": new_student
    }


# READ (GET)
@app.get("/students")
def get_students(db: Session = Depends(get_db)):

    students = db.query(models.Student).all()

    return {
        "students": students
    }


# UPDATE (PUT)
@app.put("/student/{student_id}")
def update_student(student_id: int,
                   updated_student: schemas.Student,
                   db: Session = Depends(get_db)):

#db.query means data read from table
    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        return {"message": "Student Not Found"}

    student.name = updated_student.name
    student.age = updated_student.age
    student.city = updated_student.city

    db.commit()
    db.refresh(student)

    return {
        "message": "Student Updated Successfully",
        "student": student
    }


# DELETE (DELETE)
@app.delete("/student/{student_id}")
def delete_student(student_id: int,
                   db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        return {"message": "Student Not Found"}

    db.delete(student)
    db.commit()

    return {
        "message": "Student Deleted Successfully"
    }


# AI API
@app.get("/ask-ai")
def ask_ai(question: str):

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=question
    )

    return {
        "question": question,
        "answer": response.text
    }



@app.get("/pdf-read")
def langchain_read():

    loader = PyPDFLoader("uploads/example.pdf.pdf")

    documents = loader.load()

    return {
        "total_pages": len(documents),
        "first_page": documents[0].page_content
    }


@app.get("/pdf-chunks")
def langchain_chunks():

    # Read PDF
    loader = PyPDFLoader("uploads/example.pdf.pdf")
    documents = loader.load()

    # Create Splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    # Split Documents
    chunks = splitter.split_documents(documents)

    return {
        "total_chunks": len(chunks),
        "first_chunk": chunks[0].page_content,
        "metadata": chunks[0].metadata
    }



@app.get("/pdf-chunks-embeddings")
def langchain_embeddings():

    # Load PDF
    loader = PyPDFLoader("uploads/example.pdf.pdf")
    documents = loader.load()

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    # Create Embeddings
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    embedding = embedding_model.embed_query(
        chunks[0].page_content
    )

    return {
        "total_chunks": len(chunks),
        "embedding_dimension": len(embedding),
        "first_chunk": chunks[0].page_content,
        "first_embedding": embedding[:10]
    }



@app.get("/pdf-chromadb")
def langchain_chromadb():

    # Load PDF
    loader = PyPDFLoader("uploads/example.pdf.pdf")
    documents = loader.load()

    # Split PDF
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    # Embedding Model
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Store into ChromaDB
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="chroma_db"
    )

    return {
        "message": "Embeddings stored successfully in ChromaDB",
        "total_chunks": len(chunks)
    }




@app.get("/pdf-chunks-retriever")
def langchain_retriever(question: str):

    # Load Embedding Model
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load Existing ChromaDB
    vector_db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedding_model
    )

    # Create Retriever
    retriever = vector_db.as_retriever()

    # Search
    documents = retriever.invoke(question)

    return {
        "question": question,
        "retrieved_chunk": documents[0].page_content
    }


@app.get("/chat-with-pdf")
def langchain_chat(question: str):

    # Embedding Model
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load ChromaDB
    vector_db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embedding_model
    )

    # Create Retriever
    retriever = vector_db.as_retriever()

    # Retrieve Relevant Chunks
    documents = retriever.invoke(question)

    # Context
    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    # Prompt
    prompt = f"""
Answer the question only from the given context.

Context:
{context}

Question:
{question}
"""

    # Gemini
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    return {
        "question": question,
        "retrieved_context": context,
        "answer": response.text
    }






