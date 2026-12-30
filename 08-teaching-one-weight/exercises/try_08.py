import torch
w = torch.tensor(1., requires_grad=True)
for step in range(10):
    w.grad = None
    error = (w-3)**2
    error.backward()
    with torch.no_grad():
        w -= 0.1*w.grad
    print(step, round(w.item(), 2), round(error.item(), 2))
