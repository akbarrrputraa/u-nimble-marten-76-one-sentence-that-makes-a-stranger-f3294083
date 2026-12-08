"""One sentence that makes a stranger smile.

make.fun bounty: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
Writes a single warm, witty sentence to /output/entry.txt.
"""

import os

SENTENCE = "Your smile just fixed a part of my day I didn't even know was broken, and it didn't cost me a thing."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
