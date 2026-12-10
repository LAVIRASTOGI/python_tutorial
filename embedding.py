# import ollama

from ollama import Client
import numpy as np

client = Client()
model = "embeddinggemma-2"  # Or use an embedding model you've already pulled.

def embed_text(text: str) -> list[float]:
    response = client.embed(model=model, input=text, keep_alive=-1)
    return response.embeddings[0]

def cosine_similarity(vector1: list[float], vector2: list[float]) -> float:
    return np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2))


first_vector = embed_text("python is a programming language")
second_vector = embed_text("python is a programming language and it is used for web development")
third_vector = embed_text("francis is a good boy?")

print(first_vector)
print(second_vector)
print(third_vector)

print(cosine_similarity(first_vector, second_vector))
print(cosine_similarity(first_vector, third_vector))
print(cosine_similarity(second_vector, third_vector))
