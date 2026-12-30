import torch
w = torch.tensor([1., 5., 3.], requires_grad=True)
error = ((w-3)**2).sum()
print(error)
error.backward()
print(w.grad)
with torch.no_grad():
    w -= 0.1*w.grad
print(w)
