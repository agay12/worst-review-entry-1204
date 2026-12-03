import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
entry = "You've written nine hundred lines to avoid a one-line fix. I admire the commitment, but I'm blocking this pull request out of self-respect."
assert 1 <= len(entry) <= 160, len(entry)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(len(entry))
