import numpy as np
from llm.embeddings import get_embedding
from graph.neo4j_connection import Neo4jConnection

class Retriever:
    def __init__(self):
        self.db = Neo4jConnection()

    def cosine_similarity(self, a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def retrieve(self, query, top_k=3):
        query_embedding = get_embedding(query)

        data = self.db.run_query("MATCH (c:Chunk) RETURN c.text AS text, c.embedding AS embedding")

        scored = []
        for item in data:
            score = self.cosine_similarity(query_embedding, item["embedding"])
            scored.append((item["text"], score))

        scored.sort(key=lambda x: x[1], reverse=True)
        return [text for text, _ in scored[:top_k]]