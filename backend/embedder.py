import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import logging

# Embedding module for the notes app
# This handles generating embeddings and semantic search

class Embedder:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        """Initialize the embedder with a sentence transformer model"""
        print("Loading embedding model... This may take a moment.")
        self.model = SentenceTransformer(model_name)
        print("Embedding model loaded successfully!")
    
    def generate_embedding(self, text):
        """Generate embedding for a single text"""
        try:
            embedding = self.model.encode([text])
            return embedding[0].tolist()  # Convert to list for JSON serialization
        except Exception as e:
            print(f"Error generating embedding: {e}")
            return None
    
    def generate_embeddings_batch(self, texts):
        """Generate embeddings for a batch of texts"""
        try:
            embeddings = self.model.encode(texts)
            return [emb.tolist() for emb in embeddings]  # Convert to lists for JSON serialization
        except Exception as e:
            print(f"Error generating embeddings: {e}")
            return [None] * len(texts)
    
    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors"""
        # Convert to numpy arrays and reshape for cosine_similarity function
        v1 = np.array(vec1).reshape(1, -1)
        v2 = np.array(vec2).reshape(1, -1)
        
        similarity = cosine_similarity(v1, v2)[0][0]
        return float(similarity)
    
    def find_similar(self, query_embedding, note_embeddings, top_k=5):
        """Find the most similar notes to the query"""
        similarities = []
        
        for i, note_embedding in enumerate(note_embeddings):
            if note_embedding is None:
                continue
            similarity = self.cosine_similarity(query_embedding, note_embedding)
            similarities.append((i, similarity))
        
        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        # Return top_k results
        return similarities[:top_k]

# Global instance of the embedder
embedder_instance = Embedder()