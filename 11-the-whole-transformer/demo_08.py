class Counter:
    def __init__(self):
        self.total = 0
    def add(self, text):
        self.total += len(text)
    def reset(self):
        self.total = 0
counter = Counter()
counter.add("Sam")
print(counter.total)
counter.add("Sam")
print(counter.total)
other = Counter()
print(counter.total, other.total)
copy = counter
copy.add("!")
print(counter.total, copy.total)
other.add("Tom")
counter.reset()
print(counter.total, other.total)
