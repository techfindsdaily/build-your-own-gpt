import torch
from torch.nn.functional import cross_entropy
scores = torch.tensor([[2., 1., 0.], [0., 5., 1.]])
print(cross_entropy(scores, torch.tensor([0, 2])))
print(cross_entropy(scores, torch.tensor([0, -100])))
print(cross_entropy(scores[:1], torch.tensor([0])))
