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
        # --- HARD: paraphrased, avoid the PDF's own wording ---
    ("Which function runs automatically when an object goes out of scope?", {9, 10}),
    ("How can a non-member function read the private data of a class?", {10}),
    ("Does a class take up memory before any object is created?", {7}),
    ("When should I choose an interface instead of an abstract class?", {7}),
    ("Can I call a method without creating an object?", {7}),
    ("Why does Java not face the diamond problem?", {12}),
    ("What happens to nested objects if I copy an object only one level deep?", {12}),
    ("A house and its rooms: what kind of relationship is that?", {11, 12}),
    ("What is a function with no body that child classes must define?", {11}),
    ("When the method to run is decided while the program executes, what is it called?", {5, 6}),
]


if __name__ == "__main__":   # NEW: run the test only when eval.py itself is run
    hits = 0
    hits_at_1 = 0
    for question, right_pages in TESTS:
        found_pages = [c["page"] for c, _ in retrieve(question)]
        passed = any(p in right_pages for p in found_pages)
        hits += passed
        hits_at_1 += found_pages[0] in right_pages
        print(f"{'PASS' if passed else 'FAIL'}  want {sorted(right_pages)}  got {found_pages}  | {question}")

    print(f"\nHit rate @1: {hits_at_1}/{len(TESTS)} = {hits_at_1 / len(TESTS):.0%}")
    print(f"Hit rate @4: {hits}/{len(TESTS)} = {hits / len(TESTS):.0%}")