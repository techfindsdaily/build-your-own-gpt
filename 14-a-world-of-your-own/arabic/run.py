import argparse
import torch
from torch.nn import functional as F
from model import TinyGPT, V, T
from data import train, valid, encode, decode, chars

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

@torch.no_grad()
def generate(model, prompt, temperature):
    ids = encode('\n'+prompt)
    while len(ids) <= T:
        logits = model(torch.tensor([ids]))[0,-1]
        probs = F.softmax(logits/temperature, dim=-1)
        next_id = torch.multinomial(probs, 1).item()
        if chars[next_id] == '\n':
            break
        ids.append(next_id)
    return decode(ids[1:])

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--steps', type=int, default=500)
    parser.add_argument('--load', action='store_true')
    parser.add_argument('--prompt', default='Sam ')
    parser.add_argument('--temp', type=float, default=0.8)
    args = parser.parse_args()
    if not (0 < args.temp <= 5 and args.steps >= 0 and len(args.prompt)<T
            and all(c in chars and c!='\n' for c in args.prompt)):
        parser.error(
            'Check temperature (0,5], steps, prompt length and vocabulary: '
            +repr(chars))
    torch.set_num_threads(1)
    torch.manual_seed(7)
    model = TinyGPT()
    print('parameters',sum(p.numel() for p in model.parameters()))
    if args.load:
        state = torch.load('tiny.pt', map_location='cpu', weights_only=True)
        assert state['chars'] == chars
        model.load_state_dict(state['weights'])
    else:
        print('before',generate(model,args.prompt,args.temp))
        fit(model,args.steps)
    model.eval()
    torch.manual_seed(11)
    for _ in range(5):
        s = generate(model,args.prompt,args.temp)
        print(s, 'train' if s in train else 'valid' if s in valid else 'other')
