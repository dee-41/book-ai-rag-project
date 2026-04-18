# FINAL SUBMISSION - BOOK AI PLATFORM

## Features
- Django REST backend
- Book storage (SQLite)
- RAG pipeline (SentenceTransformers + ChromaDB)
- React frontend
- Q&A system

## Setup

### Backend
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

### Frontend
cd frontend
npm install
npm start

## APIs
GET /api/books/
POST /api/add/
POST /api/ask/

## Sample Questions
- What is this book about?
- Recommend similar books

## Notes
- Uses local embeddings (no API cost)
- Can be extended with OpenAI/LM Studio
