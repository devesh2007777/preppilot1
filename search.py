import re

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

from ask import chunks, embedder, embeddings

def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())

bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])

def dense_ranking(question):
    q = embedder.encode([question], normalize_embeddings=True)[0]   
    scores = embeddings @ q                                         
    return list(np.argsort(scores)[::-1])                           

def bm25_ranking(question):
    scores = bm25.get_scores(tokenize(question))   
    return list(np.argsort(scores)[::-1])  

def rrf(rankings, k = 60):
    points = {}                                   
    for ranking in rankings:                        
        for rank, pos in enumerate(ranking, start=1):
            points[pos] = points.get(pos, 0) + 1 / (k + rank)

    return sorted(points, key=points.get, reverse=True)

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(question, positions):
    pairs = [(question, chunks[i]["text"]) for i in positions]
    scores = reranker.predict(pairs)
    best_first = np.argsort(scores)[::-1]
    return [positions[j] for j in best_first]


def search(question, method = "hybrid", k = 4):
    if method == "dense":
        order = dense_ranking(question)
    elif method == "bm25":
        order = bm25_ranking(question)
    else:
        order = rrf([dense_ranking(question), bm25_ranking(question)])
        if method == "rerank":
            order = rerank(question, order[:10])
    return [chunks[i] for i in order[:k]]

def search_upload(question, emb, cards, k = 4):
    q = embedder.encode([question], normalize_embeddings=True)[0]
    by_meaning = list(np.argsort(emb @ q)[::-1])

    keyword_index = BM25Okapi([tokenize(c["text"]) for c in cards])
    by_words = list(np.argsort(keyword_index.get_scores(tokenize(question)))[::-1])

    top10 = rrf([by_meaning, by_words])[:10]
    scores = reranker.predict([(question, cards[i]["text"]) for i in top10])
    best = np.argsort(scores)[::-1][:k]
    return [(cards[top10[j]], float(scores[j])) for j in best]