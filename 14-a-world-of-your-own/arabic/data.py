from itertools import product
from random import Random

names = [
    'سام',
    'عمر',
    'زياد',
    'يوسف',
    'بلال',
    'كريم',
]
actions = [
    'فتح الباب',
    'رسم القمر',
    'كتب رسالة',
    'قرأ كتابًا',
    'زرع شجرة',
    'صنع قاربًا',
]
places = [
    'في البيت',
    'قرب النهر',
    'تحت الشجرة',
    'على الشاطئ',
    'أمام المدرسة',
]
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
    print(encode('سام'), decode(encode('سام')))
    assert set(train).isdisjoint(valid)
    assert all(decode(encode(s)) == s for s in rows)
    assert max(map(len,rows))+1 <= 40
