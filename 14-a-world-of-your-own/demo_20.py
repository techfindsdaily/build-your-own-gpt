import torch
from run import batch, loss, TinyGPT
from data import train
torch.manual_seed(7)
model = TinyGPT()
x, y = batch(train[:16])
error = loss(model, x, y)
print(x.shape, round(error.item(), 4))
error.backward()
print(round(model.token.weight.grad.norm().item(), 4))
before = model.token.weight.detach().clone()
optimizer = torch.optim.AdamW(model.parameters(), lr=0.003)
optimizer.step()
print(round((model.token.weight - before).abs().max().item(), 4))
print(round(loss(model, x, y).item(), 4))
