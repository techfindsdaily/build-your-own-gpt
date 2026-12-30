from demo_11 import table
for c in table:
    if len(table[c]) == 1:
        print(repr(c), list(table[c]))
