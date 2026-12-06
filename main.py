import os

LINE = (
    "Nine years I've watched the 2 a.m. you: barefoot, one spoon, no bowl, "
    "eating straight from me. Dinner-party you is just you with a bowl."
)


def main():
    assert 1 <= len(LINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
