import time
import random
import string
import fuzzy_fast

print("Generating 100,000 random strings...")
def random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

database = [random_string() for _ in range(100_000)]

database.append("rust_is_fast") 
target_query = "rust_is_fust"

def python_levenshtein(s1, s2):
    if len(s1) < len(s2):
        return python_levenshtein(s2, s1)
    if len(s2) == 0:
        return len(s1)
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]

print("\n--- Starting Python Race ---")
start_py = time.time()

results_py = []
for item in database:
    score = python_levenshtein(item, target_query)
    results_py.append((item, score))
results_py.sort(key=lambda x: x[1])
top_py = results_py[:5]

end_py = time.time()
print(f"Python Result: {top_py[0]}")
print(f"Python Time:   {end_py - start_py:.4f} seconds")

print("\n--- Starting Rust Race ---")
start_rust = time.time()
top_rust = fuzzy_fast.search(database, target_query, 5)

end_rust = time.time()
print(f"Rust Result:   {top_rust[0]}")
print(f"Rust Time:     {end_rust - start_rust:.4f} seconds")

speedup = (end_py - start_py) / (end_rust - start_rust)
print(f"\nRust was {speedup:.1f}x faster than Python")