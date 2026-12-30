import random
from collections import Counter
from itertools import product
from data import train, chars

table = {a + b: Counter() for a, b in product(chars, chars)}
for row in train:
    text = "\n" + row + "\n"
    for a, b, c in zip(text, text[1:], text[2:]):
        table[a + b][c] += 1

random.seed(7)
for _ in range(5):
    text = "\nS"
    while text[-1] != "\n":
        sheet = table[text[-2:]]
        text += random.choices(list(sheet), sheet.values())[0]
    print(text[1:-1])
