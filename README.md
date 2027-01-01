# Ask the Docs

A small AI assistant that answers questions from a document, and says "I don't know" when the document doesn't have the answer. It uses **RAG** (retrieval-augmented generation): it finds the relevant parts of the document first, then asks Gemini to answer from only those parts.

**Live demo:** [https://ansh-ask-the-docs.streamlit.app](https://ansh-ask-the-docs.streamlit.app)

> **Note:** the document is a **made-up sample handbook** for an imaginary cafe. Don't put private or personal documents into the free Gemini tier.

## How it works

1. **Split.** The handbook is cut into chunks at blank lines, one topic per chunk.
2. **Embed.** Each chunk is turned into a list of 3072 numbers (an embedding) using `gemini-embedding-001`, so that texts with similar meaning get similar numbers. This happens once, when the app starts.
3. **Retrieve.** Your question is embedded too. Cosine similarity finds the 3 chunks closest in meaning. Chunks below a score of 0.62 are ignored, so unrelated questions don't reach the model.
4. **Answer.** Only those chunks go to Gemini, with the instruction to answer from the text only and to say it doesn't know if the answer isn't there.
5. **Show sources.** The page lists which chunks were used, so you can check the answer.

Meaning-based search finds the right chunk even when the words differ: "Can I get my money back?" finds the refund rules.

## Features

- Chat page built with Streamlit, with chat history and a "Sources used" section under each answer
- Tries several Gemini models in order if one is busy or unavailable
- Retries embedding requests if the service returns an error
- API key kept outside the code (in a `.env` file locally, and in Streamlit secrets online)

## Files

| File | What it does |
| --- | --- |
| `app.py` | The Streamlit chat page |
| `retrieval.py` | Loads the text and splits it into chunks |
| `embeddings.py` | Embeddings, cosine similarity and finding the best chunks |
| `llm.py` | Calls Gemini, with a fallback list of models |
| `ask_docs.py` | The prompt builder, and a terminal version of the assistant |
| `cafe_handbook.txt` | The sample document |
| `hello_gemini.py` | My first Gemini API call |
| `try_retrieval.py`, `try_semantic.py` | Small scripts to test word matching and meaning matching |

## Run it on your computer

1. Install the packages:
   ```
   pip install -r requirements.txt
   ```
2. Get a free API key from Google AI Studio and put it in a file called `.env` in the project folder:
   ```
   GEMINI_API_KEY=your-key-here
   ```
3. Start the page:
   ```
   streamlit run app.py
   ```

## Limits

- It only knows what is in `cafe_handbook.txt`. It can't answer anything else, by design.
- The similarity cut-off (0.62) was chosen from a small number of test questions.
- The free Gemini tier has rate limits, and models can be busy, so answers can be slow or fail at times.
- The live demo may be asleep if nobody has used it for a while. Click the button to wake it up.

## Tools

Python, Streamlit, Google Gemini API (`google-genai`), `python-dotenv`
