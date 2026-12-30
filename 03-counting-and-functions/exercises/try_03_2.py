def pairs(text):
    return list(zip(text[:-1], text[1:]))
def follows(text, first, second):
    total = 0
    for pair in pairs(text):
        if pair == (first, second):
            total = total + 1
    return total
print(follows("Sam Sid Sam", "S", "a"))
print(follows("Sam made a boat.", "a", "t"))
