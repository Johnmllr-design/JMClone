import chromadb
from sentence_transformers import SentenceTransformer
import uuid

class Memory:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection("voice_memory")
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

    def add(self, text):
        embedding = self.embedder.encode(text).tolist()
        self.collection.add(
            ids=[str(uuid.uuid4())],
            documents=[text],
            embeddings=[embedding]
        )

    def search(self, query, k=5):
        embedding = self.embedder.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=k
        )
        return results["documents"][0] if results["documents"] else []