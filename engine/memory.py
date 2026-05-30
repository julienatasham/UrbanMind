import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer

MEMORY_FILE = "memory.json"

model = SentenceTransformer("all-MiniLM-L6-v2")


class Memory:
    def __init__(self):
        if not os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, "w") as f:
                json.dump([], f)

    def load(self):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)

    def save(self, data):
        with open(MEMORY_FILE, "w") as f:
            json.dump(data, f, indent=2)

    # store memory WITH embeddings
    def add(self, role, content):
        data = self.load()

        vector = model.encode(content).tolist()

        data.append({
            "role": role,
            "content": content,
            "vector": vector
        })

        self.save(data)

    # retrieve only relevant memories
    def search(self, query, top_k=5):
        data = self.load()
        if not data:
            return []

        query_vec = np.array(model.encode(query))

        scored = []

        for item in data:
            vec = np.array(item["vector"])

            score = np.dot(query_vec, vec) / (
                np.linalg.norm(query_vec) * np.linalg.norm(vec)
            )

            scored.append((score, item))

        scored.sort(key=lambda x: x[0], reverse=True)

        return [item["content"] for score, item in scored[:top_k]]