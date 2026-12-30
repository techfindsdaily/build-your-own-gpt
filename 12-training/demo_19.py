import torch
from model import TinyGPT
from run import batch
torch.manual_seed(7)
model = TinyGPT()
x, y = batch(["Sam"])
print(model(x).shape)
print(sum(p.numel() for p in model.parameters()))
print((30 + 40) * 48, 48 * 48 + 48)
print(3 * (48 * 48 + 48), 3 * 2 * 48,
      (48 * 192 + 192) + (192 * 48 + 48), 48 * 30 + 30)
