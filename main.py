import os

ENTRY = (
    "He retyped my sentence word for word, moved a single comma, "
    "and called the result 'more human'."
)

GATE_MAX = 280

assert 1 <= len(ENTRY) <= GATE_MAX, "entry over the gate limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
