from data import train
parts = ["Sam", "made a boat", "on the beach"]
print([sum(part in s for s in train) for part in parts])
