import time
import random

# --- AI-Suggested Version (like GitHub Copilot) ---
def sort_dicts_by_key(data, key):
    """Sort a list of dictionaries by a specific key."""
    return sorted(data, key=lambda x: x.get(key, None))

# --- Manual Implementation (Bubble Sort) ---
def sort_dicts_by_key_manual(data, key):
    """Manually sort a list of dictionaries by a specific key using bubble sort."""
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j].get(key, None) > data[j + 1].get(key, None):
                data[j], data[j + 1] = data[j + 1], data[j]
    return data

# --- Test Data ---
data = [{"name": f"Person{i}", "age": random.randint(18, 60)} for i in range(1000)]

# --- Test Copilot Version ---
start = time.time()
sorted_ai = sort_dicts_by_key(data, "age")
ai_time = time.time() - start

# --- Test Manual Version ---
start = time.time()
sorted_manual = sort_dicts_by_key_manual(data.copy(), "age")
manual_time = time.time() - start

# --- Verify Correctness ---
same_result = sorted_ai == sorted_manual

# --- Print Results ---
print("✅ Same Result:", same_result)
print(f"⚙️  AI (Copilot) Sort Time: {ai_time:.6f} seconds")
print(f"🐢 Manual (Bubble Sort) Time: {manual_time:.6f} seconds")

if ai_time < manual_time:
    print("\n🚀 AI version is faster and more efficient!")
else:
    print("\n🐢 Manual version is slower (as expected).")
