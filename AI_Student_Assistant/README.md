# AI Student Assistant

## Project Overview
AI Student Assistant is a full-stack application built using FastAPI and Flutter. It allows users to manage students, upload PDF documents, and ask questions based on the uploaded PDFs using AI.

## Features

- Student CRUD operations
- PDF upload
- AI chat with PDF
- Vector database (ChromaDB)
- Gemini API integration
- Flutter Web frontend
- FastAPI backend

## Tech Stack

- Frontend: Flutter
- Backend: FastAPI
- Database: SQLite
- Vector Database: ChromaDB
- AI Model: Google Gemini
- Embeddings: HuggingFace
- LangChain


## Project Structure

AI_Student_Assistant/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── uploads/
├── frontend/
│   ├── lib/
│   ├── assets/
│   └── pubspec.yaml
└── README.md




## Architecture Document

Flutter Frontend
        │
        ├── Flutter UI
        │
        │ HTTP REST API
        ▼
FastAPI Backend
        │
        ├── Student CRUD
        │        │
        │        ▼
        │    SQLite Database
        │
        ├── PDF Upload
        │        │
        │        ▼
        │     uploads/
        │
        ├── PDF Loader
        │
        ├── Text Splitter
        │
        ├── HuggingFace Embeddings
        │
        ├── Store in ChromaDB
        │
        └── Ask Question
        │
        └── Retrieve Relevant Chuncks
        │
        └── Gemini AI
                 │
                 ▼
          Answer returned to Flutter