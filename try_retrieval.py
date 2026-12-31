from retrieval import load_text, split_into_chunks, top_chunks

chunks = split_into_chunks(load_text("cafe_handbook.txt"))
print(len(chunks))

questions = [
    "Is delivery free?",
    "is WiFi availaible",
    "Can I cancel my order?",
    "Do you use fresh ingredients?",
    "do you also serve non-veg",
    "What is the refund time?",
    "Can I return my food?",
    "Who is the prime minister?",
    "is any arrangement possible for parties?"
]

for question in questions:
    found = top_chunks(question, chunks, k=3)
    print(question, "->", [c.split("\n")[0] for c in found])