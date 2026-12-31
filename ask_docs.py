from embeddings import embed_chunks, top_chunks_by_meaning
from llm import ask
from retrieval import load_text, split_into_chunks

MIN_SCORE = 0.62
def build_prompt(question, chunks):
    context = "\n\n".join(chunks)
    return (
        "Answer using only the text below. "
        "If the text does not contain the answer, say you don't know.\n\n"
        f"Text:\n{context}\n\n"
        f"Question: {question}"
    )


def answer_question(question, chunks, chunk_vectors):
    found = top_chunks_by_meaning(question, chunks, chunk_vectors, k=3, min_score=MIN_SCORE)
    if not found:
        return "I could not find anything about that in the document."
    return ask(build_prompt(question, found))


def main():
    chunks = split_into_chunks(load_text("cafe_handbook.txt"))
    chunk_vectors = embed_chunks(chunks)
    while True:
        question = input("Ask a question (or type quit): ")
        if question.strip().lower() == "quit":
            break
        print(answer_question(question, chunks, chunk_vectors))
        print()


if __name__ == "__main__":
    main()