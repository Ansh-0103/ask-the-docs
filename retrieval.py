import re

STOPWORDS = {
    "a", "an", "the", "is", "are", "do", "does", "i", "my", "me", "you", "we",
    "can", "to", "of", "in", "on", "for", "and", "or", "it", "if", "at", "how",
    "what", "when", "your", "our", "with", "be", "will", "about", "tell", "get",
    "have", "any", "there", "this", "that",
}


def load_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_into_chunks(text):
    parts = text.split("\n\n")
    return [p.strip() for p in parts if p.strip()]


def get_words(text):
    words = re.findall(r"[a-z0-9']+", text.lower())
    return {w for w in words if w not in STOPWORDS}


def score_chunk(question, chunk):
    return len(get_words(question) & get_words(chunk))


def top_chunks(question, chunks, k=2):
    scored = [(score_chunk(question, c), c) for c in chunks]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [c for score, c in scored[:k] if score > 0]