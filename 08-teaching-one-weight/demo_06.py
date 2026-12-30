def pairs(text):
    return list(zip(text[:-1], text[1:]))
print(pairs("Sam"))
assert pairs("S") == []
assert pairs("") == []
print(len(pairs("Sam made a boat.")))
counts = {}
for pair in pairs("Sam Sid Sam"):
    counts[pair] = counts.get(pair, 0) + 1
print(counts[("S", "a")], counts[("S", "i")])
