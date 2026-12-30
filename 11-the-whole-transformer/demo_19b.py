import torch
from torch import nn
print(nn.LayerNorm(3)(torch.tensor([100., 200., 300.])))
print(nn.GELU()(torch.tensor([-3., 0., 3.])))
