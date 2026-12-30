import torch
from torch.nn.functional import cross_entropy
scores = torch.tensor([2.,1.,0.])
print((scores + 10).softmax(0))
print(cross_entropy(scores, torch.tensor(0)))
