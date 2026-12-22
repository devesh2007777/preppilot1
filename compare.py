from eval import TESTS
from search import search

n = len(TESTS)
print(f"{'method':8} {'hit@1':>7} {'hit@4':>7}")

for method in ("dense", "bm25", "hybrid", "rerank"):
    hits1 = hits4 = 0
    for question, right_pages in TESTS:
        pages = [c["page"] for c in search(question, method)]
        hits1 += pages[0] in right_pages
        hits4 += any(p in right_pages for p in pages)
    print(f"{method:8} {hits1:>4}/{n} {hits4:>4}/{n}")