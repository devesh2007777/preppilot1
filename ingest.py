import json
from pathlib import Path

import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

DATA_DIR = Path("data")
INDEX_DIR = Path("index")
CHUNK_SIZE = 400
OVERLAP = 150

def chunks_from_pdf(pdf, name):
    cards = []
    reader = PdfReader(pdf)
    for page_num, page in enumerate(reader.pages, start = 1):
        text = (page.extract_text() or "").strip()
        for piece in chunk_text(text):
            cards.append({"text" : piece, "source" : name, "page" : page_num})
    return cards    

def chunk_text(text, size = CHUNK_SIZE, overlap = OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start: start + size])
        start += size - overlap
    return chunks


def load_chunks():
    all_chunks = []
    for pdf_path in DATA_DIR.glob("*.pdf"):
        all_chunks += chunks_from_pdf(pdf_path, pdf_path.name)
    return all_chunks


if __name__ == "__main__":
    chunks = load_chunks()
    if not chunks:
        raise SytemExit("No text found pdf whose text can select")
    print(f"made {len(chunks)} chunks")
    print("sample", chunks[0])

    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode([c["text"] for c in chunks], normalize_embeddings=True, show_progress_bar=True)

    INDEX_DIR.mkdir(exist_ok=True)
    np.save(INDEX_DIR / "embeddings.npy", embeddings)
    with open (INDEX_DIR / "chunks.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False)
    print("saved index /, shape", embeddings.shape)