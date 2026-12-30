import torch
from collections import Counter
from run import TinyGPT, generate
from data import train, valid
model = TinyGPT()
model.load_state_dict(torch.load("tiny.pt")["weights"])
torch.manual_seed(11)
texts = [generate(model, "", 0.5) for _ in range(100)]
kinds = ["train" if s in train else "valid" if s in valid else "other"
         for s in texts]
print(Counter(kinds), len(set(texts)))
print([s for s in texts if s not in train + valid][:3])
