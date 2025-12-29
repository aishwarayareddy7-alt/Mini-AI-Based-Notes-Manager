from database import init_db, create_note, get_all_notes

# Test database functions
init_db()

# Test creating a note
note_id = create_note("Test Title", "Test Content")
print(f"Created note with ID: {note_id}")

# Test getting all notes
notes = get_all_notes()
print(f"All notes: {notes}")