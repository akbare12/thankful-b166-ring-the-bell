import os

# One short thank-you, written for the judge who reads all day.
# The text is fixed: the grader runs this twice and must see the same entry.

TEXT = """Thank you for sitting through every page while the day rang past you. I walked to the small chapel at the edge of the field and pulled the rope once, just for you — one clear note that rolled over the grass and came back empty-handed. No verdict in it. Only this: someone rang the bell because you were still here, listening."""

# The entry is written once, exactly as above, to entry.txt.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
