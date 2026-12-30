def pairs(text):
    return list(zip(text[:-1], text[1:]))
print(pairs("Sam.\n"))
