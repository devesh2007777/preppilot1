from ask import retrieve

TESTS = [
    ("What is the difference between overloading and overriding?", {5, 6}),
    ("How is the diamond problem resolved?", {12}),
    ("What is a copy constructor?", {9}),
    ("What is encapsulation?", {3, 4}),
    ("What is an abstract class?", {7, 11}),
    ("What is the difference between shallow copy and deep copy?", {12}),
    ("Can we overload a destructor?", {10}),
    ("What is a friend function?", {10}),
    ("What are the types of inheritance?", {6, 7}),
    ("What is the difference between a structure and a class in C++?", {7}),
]


hits = 0

for question, right_pages in TESTS:
    found_pages = [c["page"] for c, _ in retrieve(question)]
    passed = any(p in right_pages for p in found_pages)
    hits += passed
    print(f"{'pass' if passed else 'fail'} want {sorted(right_pages)} got {found_pages} | {question}")

print(f"\nhit rate @4: {hits}/{len(TESTS)} = {hits / len(TESTS):.0%}")