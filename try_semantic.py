from embeddings import embed_chunks, embed_texts, cosine_similarity
from retrieval import load_text, split_into_chunks

chunks = split_into_chunks(load_text("cafe_handbook.txt"))
vectors = embed_chunks(chunks)
print(len(vectors), "vectors, each with", len(vectors[0]), "numbers")

questions = [
    "Is delivery free?",
    "is WiFi availaible",
    "Can I cancel my order?",
    "Can I return my food?",
    "Can I get my money back?",
    "is any arrangement possible for parties?",
    "Who is the prime minister?",
]

for question in questions:
    q_vector = embed_texts([question], "RETRIEVAL_QUERY")[0]
    scored = sorted(
        ((cosine_similarity(q_vector, v), c.split("\n")[0]) for v, c in zip(vectors, chunks)),
        reverse=True,
    )
    print(question)
    for score, heading in scored[:3]:
        print("   ", round(score, 3), heading)