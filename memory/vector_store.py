import chromadb
from chromadb.utils import embedding_functions
import uuid
from typing import List, Dict, Any
from utils.logger import logger
import os

class VectorMemory:
    def __init__(self, collection_name: str = "timelens_memory"):
        self.persist_directory = os.path.abspath("chroma_db")
        self.client = chromadb.PersistentClient(path=self.persist_directory)
        
        # Use a lightweight local embedding model
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            embedding_function=self.embedding_fn
        )
        logger.info(f"VectorMemory initialized at {self.persist_directory}")

    def add_memory(self, text: str, metadata: Dict[str, Any] = None):
        """Adds a text memory to the vector store."""
        try:
            if metadata is None:
                metadata = {}
            
            # Ensure metadata values are strings, ints, floats, or bools (Chroma requirement)
            clean_metadata = {k: str(v) for k, v in metadata.items()}
            
            self.collection.add(
                documents=[text],
                metadatas=[clean_metadata],
                ids=[str(uuid.uuid4())]
            )
            logger.info(f"Added memory to vector store: {text[:50]}...")
        except Exception as e:
            logger.error(f"Failed to add memory to vector store: {e}")

    def search_memory(self, query: str, limit: int = 5) -> List[str]:
        """Searches for relevant memories."""
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=limit
            )
            
            if results and results['documents']:
                return results['documents'][0]
            return []
        except Exception as e:
            logger.error(f"Failed to search vector store: {e}")
            return []

# Global instance
vector_memory = VectorMemory()
