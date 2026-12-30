from run import batch
from data import decode
x, y = batch(["Sam", "To"])
print(repr(decode(x[0])), repr(decode(y[0])))
print(x[1], y[1])
print((y != -100).sum())
