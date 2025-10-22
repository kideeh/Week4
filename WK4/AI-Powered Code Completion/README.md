# Task 1: AI-Powered Code Completion

## Objective
The goal of this task is to write a Python function to sort a list of dictionaries by a specific key, using AI-assisted coding (GitHub Copilot or Tabnine). The AI-generated code is compared with a manual implementation to evaluate efficiency and readability.

---

## AI-Suggested Implementation
```python
def sort_dicts_by_key(data, key):
    """Sort a list of dictionaries by a specific key."""
    return sorted(data, key=lambda x: x.get(key, None))
def sort_dicts_by_key_manual(data, key):
    """Manually sort a list of dictionaries by a specific key using bubble sort."""
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j].get(key, None) > data[j + 1].get(key, None):
                data[j], data[j + 1] = data[j + 1], data[j]
    return data
data = [{"name": "Alice", "age": 25}, {"name": "Bob", "age": 20}]

print(sort_dicts_by_key(data, "age"))
print(sort_dicts_by_key_manual(data.copy(), "age"))
Analysis

The AI-generated function uses Python’s built-in sorted() function with a lambda expression. Internally, it relies on the Timsort algorithm with a time complexity of O(n log n). This makes it highly efficient, concise, and stable for large datasets. The code is clean, readable, and follows Pythonic best practices.

The manual implementation uses bubble sort, which repeatedly compares and swaps adjacent elements. Its time complexity is O(n²), making it inefficient for larger lists. While it correctly sorts the data, it is slower and more verbose.
Testing with sample data confirmed that both implementations return the same results. However, the AI-generated version executes significantly faster and is easier to maintain. This demonstrates the value of AI-powered code completion tools: they generate optimized, production-ready code quickly, improving both development speed and program efficiency.