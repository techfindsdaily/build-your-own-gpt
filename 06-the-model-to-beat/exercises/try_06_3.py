import random
from collections import Counter
from data import train, chars

table = {c: Counter() for c in chars}
for row in train:
    text = "\n" + row + "\n"
    for a, b in zip(text, text[1:]):
        table[a][b] += 1

if __name__ == "__main__":
    random.seed(7)
    for _ in range(5):
        first = table["\n"]
        text = random.choices(list(first), first.values())[0]
        while text[-1] != "\n":
            sheet = table[text[-1]]
            text += random.choices(list(sheet), sheet.values())[0]
        print(text[:-1])
