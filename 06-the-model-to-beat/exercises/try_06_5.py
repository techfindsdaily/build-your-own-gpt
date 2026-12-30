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
    texts = []
    for _ in range(1000):
        text = "S"
        while text[-1] != "\n":
            sheet = table[text[-1]]
            text += random.choices(list(sheet), sheet.values())[0]
        texts.append(text[:-1])
    print(len(texts), set(texts) & set(train))
