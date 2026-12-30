from itertools import product
from random import Random

names = ['Sam','Leo','Max','Tom','Ben','Jay']
actions = ['washed a cup', 'cut carrots', 'cooked rice',
           'made bread', 'peeled apples', 'set a plate']
places = ['at home', 'by the window', 'at dawn',
          'before lunch', 'in the kitchen']
rows = [f'{name} {action} {place}.'
        for name, action, place in product(names,actions,places)]
Random(42).shuffle(rows)
train, valid = rows[:150], rows[150:]

chars = sorted(set('\n'.join(train)+'\n'))
stoi = {ch:i for i,ch in enumerate(chars)}

def encode(text):
    return [stoi[c] for c in text]

def decode(ids):
    return ''.join(chars[i] for i in ids)

if __name__ == '__main__':
    print(len(train), len(valid), len(chars))
    print(train[:3])
    print(encode('Sam'), decode(encode('Sam')))
    assert set(train).isdisjoint(valid)
    assert all(decode(encode(s)) == s for s in rows)
    assert max(map(len,rows))+1 <= 40
