from pathlib import Path
path = Path("names.txt")
path.write_text("Sam\nTom\nBen", encoding="utf-8")
for name in path.read_text(encoding="utf-8").split("\n"):
    print(name, len(name))
