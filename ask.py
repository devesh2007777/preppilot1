import json
import os

import numpy as np
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer

MODEL = "openai/gpt-oss-120b"

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

embedder = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = np.load("index/embeddings.npy")
with open("index/chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

def retrieve(question, k = 4):
    q = embedder.encode([question], normalize_embeddings=True)[0]
    scores = embeddings @ q
    top = np.argsort(scores)[::-1][:k]
    return [(chunks[i], float(scores[i])) for i in top]

def answer(question):
    hits = retrieve(question)

    context = "\n\n".join(f"[{n}] ({c['source']}, p.{c['page']})\n {c['text']}"
                          for n, (c, _) in enumerate(hits, start = 1))
    prompt = ("Answer the question using ONLY the context below. Cite sources like [1]. "
        'If the answer is not in the context, say "Not in my notes."\n\n'
        f"Context:\n{context}\n\nQuestion: {question}")
    resp = client.chat.completions.create(model = MODEL, messages = [{"role" : "user", "content": prompt}], temperature = 0)
    return resp.choices[0].message.content, hits

if __name__ == "__main__":
   while True:
       q = input("\nAsk (or 'quit'): ").strip()
       if not q:
           continue
       if q.lower() == "quit":
           break
       text, hits = answer(q)
       print("\n" + text)
       print("\nSources:")
       for n, (c, score) in enumerate(hits, start = 1):
           print(f"[{n}] {c['source']} p.{c['page']} (score {score:.2f})")