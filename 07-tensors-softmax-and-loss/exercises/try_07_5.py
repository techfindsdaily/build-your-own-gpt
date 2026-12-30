import math
from data import train
from demo_11 import table

surprise = []
for row in train:
    text = "\n" + row + "\n"
    for a, b in zip(text, text[1:]):
        slice = table[a][b] / sum(table[a].values())
        surprise.append(-math.log(slice))

print(len(surprise), sum(surprise) / len(surprise))
