from data import train, valid
who = [row.split()[0] for row in valid]
print(len(train), len(valid), sorted(set(who)))
print(set(train) & set(valid))
trial = valid + [train[0]]
print(set(train) & set(trial))
