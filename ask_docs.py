from llm import ask
from retrieval import load_text, split_into_chunks, top_chunks


def build_prompt(question, chunks):
    context = "\n\n".join(chunks)
    return (
        "Answer using only the text below. "
        "If the text does not contain the answer, say you don't know.\n\n"
        f"Text:\n{context}\n\n"
        f"Question: {question}"
    )


def answer_question(question, chunks):
    found = top_chunks(question, chunks, k=3)
    if not found:
        return "I could not find anything about that in the document."
    return ask(build_prompt(question, found))


def main():
    chunks = split_into_chunks(load_text("cafe_handbook.txt"))
    while True:
        question = input("Ask a question (or type quit): ")
        if question.strip().lower() == "quit":
            break
        print(answer_question(question, chunks))
        print()


if __name__ == "__main__":
    main()