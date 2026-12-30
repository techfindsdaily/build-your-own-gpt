import torch
from torch.nn import functional as F
from run import TinyGPT, batch
from data import chars
model = TinyGPT()
model.load_state_dict(torch.load("tiny.pt")["weights"])
x, y = batch(["Sam made a boat on the beach."])
costs = F.cross_entropy(model(x)[0], y[0], reduction="none")
for i, cost in zip(y[0].tolist(), costs.tolist()):
    if cost > 0.5:
        print(repr(chars[i]), round(cost, 1))
