"""Chicken For Keys: the dog has acted, and the cat can prove it."""

import os

ENTRY = "I buried your keys in one of 9 holes by the fence at dawn. Bring the whole roast chicken from the fridge by 6 and I will show you which. The cat knows too."
CAP = 160

assert ENTRY.isascii(), "entry must be plain ASCII"
assert len(ENTRY.encode("utf-8")) <= CAP, "entry exceeds byte cap"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(ENTRY)

print(len(ENTRY.encode("utf-8")))
