# AI Notes Manager

A simple notes management application with semantic search capabilities powered by AI.

## Overview

This application allows users to:
- Add notes with titles and content
- Search notes using natural language queries
- View notes in a clean, responsive interface

The semantic search functionality uses sentence transformers to find notes that are contextually similar to the search query, even if they don't contain the exact same words.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite
- **Frontend**: React (with Vite)
- **AI/ML**: Sentence Transformers for embeddings and semantic search

## Architecture

The application consists of three main components:

1. **Backend API** - Built with FastAPI, providing endpoints for note management and semantic search
2. **Database Layer** - SQLite database with a notes table that stores titles, content, and embeddings
3. **Frontend UI** - React application that communicates with the backend API

## How AI Search Works

The AI search functionality works in the following steps:

1. When a note is created, its content is converted to an embedding vector using a sentence transformer model
2. The embedding is stored in the database alongside the note
3. When a search query is made, it's also converted to an embedding
4. Cosine similarity is calculated between the query embedding and all stored note embeddings
5. Notes are ranked by similarity score and returned to the user

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the backend server:
   ```bash
   python main.py
   ```
   The backend will be available at `http://127.0.0.1:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the frontend development server:
   ```bash
   npm run dev
   ```
   The frontend will be available at `http://localhost:3000`

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /notes` - Create a new note
- `GET /notes` - Get all notes
- `POST /search` - Search notes using semantic search

## File Structure

```
notes-ai-manager/
├── backend/
│   ├── main.py          # Main FastAPI application
│   ├── database.py      # Database operations
│   ├── models.py        # Pydantic models
│   ├── embedder.py      # Embedding functionality
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx      # Main React component
│   │   ├── App.css      # Styles
│   │   └── main.jsx     # React entry point
│   ├── index.html       # HTML template
│   ├── package.json     # Frontend dependencies
│   └── vite.config.js   # Vite configuration
├── README.md
├── DECLARATION.md
└── notes.md
```

## Trade-offs and Considerations

- **SQLite vs. PostgreSQL**: SQLite was chosen for simplicity and local development, but PostgreSQL would be better for production
- **In-memory similarity vs. Vector DB**: Current implementation computes similarities in memory, which is fine for small datasets but doesn't scale
- **No authentication**: Time constraints prevented implementing user authentication
- **Basic UI**: Focus was on functionality rather than advanced UI/UX design