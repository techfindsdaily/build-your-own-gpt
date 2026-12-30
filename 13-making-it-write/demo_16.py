import torch
from torch import nn
from model import V, D, T
from run import batch
token = nn.Embedding(V, D)
position = nn.Embedding(T, D)
x, y = batch(["Sam"])
print(x.shape, token(x).shape)
two = token(torch.tensor([9, 9]))
mixed = two + position(torch.tensor([0, 1]))
same = two + position(torch.tensor([0, 0]))
print(torch.equal(mixed[0], mixed[1]), torch.equal(same[0], same[1]))
