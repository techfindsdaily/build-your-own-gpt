import torch
scores = torch.tensor([2., 1., 0.])
for temp in (0.5, 1.0, 1.5):
    print(temp, (scores / temp).softmax(0))
