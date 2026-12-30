import torch
print(torch.ones(4, 4).triu(1))
print(torch.tensor([2., 1., 0.]).softmax(0))
print(torch.tensor([2., 1., -torch.inf]).softmax(0))
