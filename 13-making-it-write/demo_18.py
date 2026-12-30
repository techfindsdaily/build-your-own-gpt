import torch
from model import Attention, D
torch.manual_seed(7)
a = Attention()
x = torch.randn(1, 4, D)
y = x.clone()
y[:, 3] += 10
change = (a(x) - a(y)).abs().amax(-1)
print(change)
