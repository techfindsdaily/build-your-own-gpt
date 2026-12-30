text = "Sam Sid"
counts = {}
for c in text:
    counts[c] = counts.get(c, 0) + 1
print(counts["S"], sum(counts.values()), len(text))
assert sum(counts.values()) == len(text)
