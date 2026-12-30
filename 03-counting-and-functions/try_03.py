def count(text):
    counts = {}
    for c in text:
        counts[c] = counts.get(c, 0) + 1
    return counts
print(count("Sam"))
print(count("Tom Tom"))
print(count(""))
