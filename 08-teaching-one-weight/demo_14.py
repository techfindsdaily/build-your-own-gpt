import torch
for rate in (0.1, 0.5, 1.0, 1.1):
    w = torch.tensor(1., requires_grad=True)
    ((w-3)**2).backward()
    with torch.no_grad():
        w -= rate*w.grad
    print(rate, round(w.item(), 2), round(((w-3)**2).item(), 2))
