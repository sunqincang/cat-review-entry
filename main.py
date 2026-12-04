import os

# One fixed cat review, written byte-for-byte: two stars, a great laptop
# bed, a terrible door policy, and 3am zoomies that get no applause.
line = "Two stars: great laptop bed, terrible door policy, and my 3am zoomies get no applause."

# No trailing newline: the gate counts the file's characters (1 to 120),
# so the program writes exactly the line, nothing more.

# The harness runs the entry with /output as its output directory; honor
# MAKEFUN_OUTPUT_DIR when the runner sets one, otherwise use /output.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
