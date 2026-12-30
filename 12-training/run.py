import torch
from torch.nn import functional as F
from model import TinyGPT, V, T
from data import train, valid, encode, chars

def batch(rows):
    pairs = [encode('\n'+s+'\n') for s in rows]
    width = max(map(len, pairs))-1
    assert width <= T
    x = torch.zeros(len(rows), width, dtype=torch.long)
    y = torch.full_like(x, -100)
    for i, seq in enumerate(pairs):
        n = len(seq)-1
        x[i,:n] = torch.tensor(seq[:-1])
        y[i,:n] = torch.tensor(seq[1:])
    return x, y

def loss(model, x, y):
    return F.cross_entropy(model(x).reshape(-1,V), y.flatten(), ignore_index=-100)

def fit(model, steps):
    x,y = batch(train)
    vx,vy = batch(valid)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.003)
    for step in range(steps+1):
        if step % 100 == 0 or step == steps:
            model.eval()
            with torch.no_grad():
                print(step, 'train %.4f valid %.4f'
                      % (loss(model,x,y), loss(model,vx,vy)))
            model.train()
        if step == steps:
            break
        idx = torch.randint(len(x),(16,))
        optimizer.zero_grad()
        error = loss(model,x[idx],y[idx])
        error.backward()
        optimizer.step()
    torch.save({'weights':model.state_dict(),'chars':chars},'tiny.pt')
