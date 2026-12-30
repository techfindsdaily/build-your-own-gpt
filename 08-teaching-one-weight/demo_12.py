import torch
x = torch.tensor([[1.,2.],[3.,4.]])
print(x @ x.T)
print(x * x.T)
