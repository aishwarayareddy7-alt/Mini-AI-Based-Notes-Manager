from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from database import init_db, create_note as db_create_note, get_all_notes as db_get_all_notes, store_embedding, get_all_notes_with_embeddings
from models import NoteCreate, NoteResponse, SearchRequest, SearchResponse
from embedder import embedder_instance

# Simple notes manager with AI search
# This is my implementation of a note-taking app with semantic search
# I'm using FastAPI for the backend and MySQL for the database

app = FastAPI()

# Add CORS middleware to allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models are defined in models.py and imported above

# Initialize database when app starts
init_db()

@app.get("/")
def read_root():
    """Simple root endpoint to check if server is running"""
    return {"message": "Notes AI Manager Backend is running!"}

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

@app.post("/notes", response_model=NoteResponse)
async def create_note(note: NoteCreate):
    """Create a new note and store it in the database"""
    try:
        # Use database module to create the note
        note_id = db_create_note(note.title, note.content)
        
        # Generate embedding for the note content
        content_to_embed = f"{note.title} {note.content}"
        embedding = embedder_instance.generate_embedding(content_to_embed)
        
        if embedding:
            # Store the embedding in the database
            store_embedding(note_id, embedding)
        
        # Return the created note
        return NoteResponse(
            id=note_id,
            title=note.title,
            content=note.content
        )
    except Exception as e:
        print(f"Error creating note: {str(e)}")
        raise e

@app.get("/notes", response_model=List[NoteResponse])
async def get_all_notes():
    """Get all notes from the database"""
    
    # Fetch all notes from database
    db_notes = db_get_all_notes()
    
    # Convert to NoteResponse objects
    notes = []
    for db_note in db_notes:
        note = NoteResponse(
            id=db_note["id"],
            title=db_note["title"],
            content=db_note["content"]
        )
        notes.append(note)
    
    return notes

@app.post("/search", response_model=SearchResponse)
async def search_notes(request: SearchRequest):
    """Search notes using semantic similarity"""
    # Generate embedding for the search query
    query_embedding = embedder_instance.generate_embedding(request.query)
    
    if not query_embedding:
        return SearchResponse(notes=[], scores=[])
    
    # Get all notes with embeddings from the database
    notes_with_embeddings = get_all_notes_with_embeddings()
    
    # Extract embeddings for similarity calculation
    note_embeddings = [note["embedding"] for note in notes_with_embeddings]
    
    # Find similar notes using cosine similarity
    similar_indices_scores = embedder_instance.find_similar(
        query_embedding, note_embeddings, request.top_k
    )
    
    # Prepare results
    search_notes = []
    scores = []
    
    for idx, score in similar_indices_scores:
        note_data = notes_with_embeddings[idx]
        note_response = NoteResponse(
            id=note_data["id"],
            title=note_data["title"],
            content=note_data["content"]
        )
        search_notes.append(note_response)
        scores.append(score)
    
    return SearchResponse(notes=search_notes, scores=scores)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)