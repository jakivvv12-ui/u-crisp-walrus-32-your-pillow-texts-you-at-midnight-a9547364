import os

TEXT = (
    "I've heard you win that argument into me six times tonight. "
    "They still don't know. Sleep."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
