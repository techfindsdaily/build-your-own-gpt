import torch
from model import T
from data import encode

def batch(rows):
    pairs = [encode('\n'+s+'\n') for s in rows]
    width = max(map(len, pairs))-1
    assert width <= T
    x = torch.zeros(len(rows), width, dtype=torch.long)
    y = torch.full_like(x, -100)
    for i, seq in enumerate(pairs):
        n = len(seq)-1
        x[i,:n] = torch.tensor(seq[:-1])
        y[i,:n] = torch.tensor(seq[1:])
    return x, y
