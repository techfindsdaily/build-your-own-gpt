from demo_11 import table
sheet = table["o"]
print(sheet.most_common(3))
print(sheet["o"] / sum(sheet.values()))
