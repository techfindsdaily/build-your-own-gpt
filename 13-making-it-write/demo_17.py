import torch
q = torch.tensor([[1.,0.]])
k = torch.tensor([[1.,0.],[0.,1.]])
v = torch.tensor([[10.],[20.]])
weights = (q @ k.T / 2**0.5).softmax(-1)
print(weights, weights @ v)
