class Counter:
    def __init__(self):
        self.total = 0
        self.counts = {}
    def add(self, text):
        self.total += len(text)
        for c in text:
            self.counts[c] = self.counts.get(c, 0) + 1
counter = Counter()
counter.add("Sam Sid")
print(counter.total, counter.counts)
assert sum(counter.counts.values()) == counter.total
