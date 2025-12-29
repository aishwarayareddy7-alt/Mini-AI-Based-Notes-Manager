import mysql.connector
from mysql.connector import Error
from sqlalchemy import create_engine, Column, Integer, String, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import sqlite3
from contextlib import contextmanager
import json

# Database management module
# This handles all database operations for the notes app

DATABASE_NAME = "notes.db"

def init_db():
    """Initialize the database with notes table"""
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT  -- Store embedding as JSON string
        )
    """)
    conn.commit()
    conn.close()

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = sqlite3.connect(DATABASE_NAME)
    try:
        yield conn
    finally:
        conn.close()

def create_note(title: str, content: str):
    """Create a new note in the database"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)",
            (title, content)
        )
        note_id = cursor.lastrowid
        conn.commit()
        return note_id

def get_all_notes():
    """Get all notes from the database"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content FROM notes")
        rows = cursor.fetchall()
        return [{"id": row[0], "title": row[1], "content": row[2]} for row in rows]

def get_note_by_id(note_id: int):
    """Get a specific note by ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content FROM notes WHERE id = ?", (note_id,))
        row = cursor.fetchone()
        if row:
            return {"id": row[0], "title": row[1], "content": row[2]}
        return None

def update_note(note_id: int, title: str, content: str):
    """Update a note in the database"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE notes SET title = ?, content = ? WHERE id = ?",
            (title, content, note_id)
        )
        conn.commit()
        return cursor.rowcount > 0

def delete_note(note_id: int):
    """Delete a note from the database"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        return cursor.rowcount > 0

def store_embedding(note_id: int, embedding):
    """Store embedding for a note"""
    embedding_str = json.dumps(embedding)
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE notes SET embedding = ? WHERE id = ?",
            (embedding_str, note_id)
        )
        conn.commit()
        return cursor.rowcount > 0

def get_note_with_embedding(note_id: int):
    """Get a note with its embedding"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content, embedding FROM notes WHERE id = ?", (note_id,))
        row = cursor.fetchone()
        if row:
            return {
                "id": row[0], 
                "title": row[1], 
                "content": row[2], 
                "embedding": json.loads(row[3]) if row[3] else None
            }
        return None

def get_all_notes_with_embeddings():
    """Get all notes with their embeddings"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content, embedding FROM notes")
        rows = cursor.fetchall()
        notes = []
        for row in rows:
            embedding = json.loads(row[3]) if row[3] else None
            notes.append({
                "id": row[0], 
                "title": row[1], 
                "content": row[2], 
                "embedding": embedding
            })
        return notes
