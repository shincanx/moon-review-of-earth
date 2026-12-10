import os

LINE = "Four billion years of watching, and the first species to stare back at me asked for a selfie."

# The bounty demands exactly one line of at most 140 characters.
assert len(LINE) <= 140, "line exceeds 140 characters"
assert "\n" not in LINE, "line must be a single line"

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
