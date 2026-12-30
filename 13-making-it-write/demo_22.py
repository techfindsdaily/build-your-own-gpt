import torch
from run import TinyGPT
from data import encode, chars
model = TinyGPT()
saved = torch.load("tiny.pt")
assert saved["chars"] == chars
model.load_state_dict(saved["weights"])
points = model(torch.tensor([encode("\nSam ")]))[0, -1]
shares, ids = points.softmax(0).topk(3)
for share, i in zip(shares.tolist(), ids.tolist()):
    print(chars[i], round(share, 2))
from run import generate
torch.manual_seed(11)
print(generate(model, "Sam ", 0.5))
for temp in (0.5, 1.0, 1.5):
    torch.manual_seed(11)
    print(temp, generate(model, "Sam ", temp))
