from model import Attention
print(Attention())
import torch
print(Attention()(torch.randn(1, 4, 48)).shape)
