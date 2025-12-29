import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  // State for notes and search
  const [notes, setNotes] = useState([]);
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [showSearchResults, setShowSearchResults] = useState(false);

  // Load notes when component mounts
  useEffect(() => {
    fetchNotes();
  }, []);

  // Function to fetch all notes from backend
  const fetchNotes = async () => {
    try {
      const response = await fetch('http://127.0.0.1:8001/notes');
      const data = await response.json();
      setNotes(data);
    } catch (error) {
      console.error('Error fetching notes:', error);
    }
  };

  // Function to add a new note
  const addNote = async (e) => {
    e.preventDefault();
    
    if (!title.trim() || !content.trim()) {
      alert('Please enter both title and content');
      return;
    }
    
    try {
      const response = await fetch('http://127.0.0.1:8001/notes', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ title, content }),
      });
      
      if (response.ok) {
        const newNote = await response.json();
        setNotes([...notes, newNote]);
        setTitle('');
        setContent('');
        alert('Note added successfully!');
      } else {
        alert('Error adding note');
      }
    } catch (error) {
      console.error('Error adding note:', error);
      alert('Error adding note');
    }
  };

  // Function to search notes
  const searchNotes = async () => {
    if (!searchQuery.trim()) {
      alert('Please enter a search query');
      return;
    }
    
    setIsLoading(true);
    setShowSearchResults(true);
    
    try {
      const response = await fetch('http://127.0.0.1:8001/search', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: searchQuery, top_k: 10 }),
      });
      
      if (response.ok) {
        const data = await response.json();
        setSearchResults(data.notes);
      } else {
        alert('Error searching notes');
      }
    } catch (error) {
      console.error('Error searching notes:', error);
      alert('Error searching notes');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="header">
        <h1>AI Notes Manager</h1>
        <p>Add notes and search them using semantic search powered by AI</p>
      </header>

      <main className="main-content">
        {/* Add Note Form */}
        <section className="add-note-section">
          <h2>Add New Note</h2>
          <form onSubmit={addNote} className="note-form">
            <div className="form-group">
              <label htmlFor="title">Title:</label>
              <input
                type="text"
                id="title"
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                placeholder="Enter note title"
                required
              />
            </div>
            <div className="form-group">
              <label htmlFor="content">Content:</label>
              <textarea
                id="content"
                value={content}
                onChange={(e) => setContent(e.target.value)}
                placeholder="Enter note content"
                rows="4"
                required
              ></textarea>
            </div>
            <button type="submit" className="btn">Add Note</button>
          </form>
        </section>

        {/* Search Section */}
        <section className="search-section">
          <h2>Search Notes</h2>
          <div className="search-form">
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Enter search query..."
              onKeyPress={(e) => e.key === 'Enter' && searchNotes()}
            />
            <button onClick={searchNotes} className="btn" disabled={isLoading}>
              {isLoading ? 'Searching...' : 'Search'}
            </button>
          </div>
        </section>

        {/* Display Results */}
        <section className="results-section">
          {showSearchResults ? (
            <div>
              <h2>Search Results</h2>
              {searchResults.length > 0 ? (
                <div className="notes-list">
                  {searchResults.map((note) => (
                    <div key={note.id} className="note-card">
                      <h3>{note.title}</h3>
                      <p>{note.content}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <p>No results found. Try a different search query.</p>
              )}
              <button 
                onClick={() => setShowSearchResults(false)} 
                className="btn btn-secondary"
              >
                Back to All Notes
              </button>
            </div>
          ) : (
            <div>
              <h2>All Notes</h2>
              {notes.length > 0 ? (
                <div className="notes-list">
                  {notes.map((note) => (
                    <div key={note.id} className="note-card">
                      <h3>{note.title}</h3>
                      <p>{note.content}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <p>No notes yet. Add your first note above!</p>
              )}
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;