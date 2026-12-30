from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain what a pivot table is in two sentences.",
)
print(response.text)
context = """A cafe named 80's Cup is open from 10 am to 8 pm.
It serves coffee, cake, pizza, cookies, burgers and other fast food.
Delivery is free for orders above Rs 500."""

question = "Is my order cancelable? what things do cafe offer?"

prompt = (
    "Answer using only this text. "
    "If the text does not contain the answer, say you don't know.\n\n"
    f"Text:\n{context}\n\n"
    f"Question: {question}"
)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt,
)
print(response.text)
