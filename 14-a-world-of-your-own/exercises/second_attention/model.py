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

class TinyGPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.token = nn.Embedding(V, D)
        self.position = nn.Embedding(T, D)
        self.attention = Attention()
        self.attention2 = Attention()
        self.norm3 = nn.LayerNorm(D)
        self.norm1 = nn.LayerNorm(D)
        self.norm2 = nn.LayerNorm(D)
        self.ff = nn.Sequential(nn.Linear(D, 4*D), nn.GELU(), nn.Linear(4*D, D))
        self.output = nn.Sequential(nn.LayerNorm(D), nn.Linear(D, V))

    def forward(self, ids):
        positions = torch.arange(ids.size(1), device=ids.device)
        x = self.token(ids) + self.position(positions)
        x = x + self.attention(self.norm1(x))
        x = x + self.attention2(self.norm3(x))
        x = x + self.ff(self.norm2(x))
        return self.output(x)
