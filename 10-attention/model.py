import torch
from torch import nn
from torch.nn import functional as F
from data import chars

V, D, T = len(chars), 48, 40

class Attention(nn.Module):
    def __init__(self):
        super().__init__()
        self.query = nn.Linear(D, D)
        self.key = nn.Linear(D, D)
        self.value = nn.Linear(D, D)

    def forward(self, x):
        q, k, v = self.query(x), self.key(x), self.value(x)
        scores = q @ k.transpose(-2,-1) / D**0.5
        future = torch.ones_like(scores, dtype=torch.bool).triu(1)
        scores = scores.masked_fill(future, -torch.inf)
        weights = F.softmax(scores, dim=-1)
        return weights @ v
