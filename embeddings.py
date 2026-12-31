import math
import time

from google.genai import errors, types

from llm import client

EMBED_MODEL = "gemini-embedding-001"


def embed_texts(texts, task_type):
    for attempt in range(3):
        try:
            result = client.models.embed_content(
                model=EMBED_MODEL,
                contents=texts,
                config=types.EmbedContentConfig(task_type=task_type),
            )
            return [e.values for e in result.embeddings]
        except errors.APIError as e:
            print("Embedding failed with code", e.code, "- retrying")
            time.sleep(2)
    raise RuntimeError("Could not get embeddings. Try again later.")


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


def embed_chunks(chunks):
    return embed_texts(chunks, "RETRIEVAL_DOCUMENT")


def top_chunks_by_meaning(question, chunks, chunk_vectors, k=3, min_score=0.0):
    question_vector = embed_texts([question], "RETRIEVAL_QUERY")[0]
    scored = [
        (cosine_similarity(question_vector, vector), chunk)
        for vector, chunk in zip(chunk_vectors, chunks)
    ]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [chunk for score, chunk in scored[:k] if score >= min_score]