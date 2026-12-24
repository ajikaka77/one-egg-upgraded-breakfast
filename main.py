import os

# Entry line for the "One Egg, One Seriously Upgraded Breakfast" bounty.
LINE = (
    "Whisk a teaspoon of cornstarch slurry into the beaten egg, "
    "then scramble low and slow: the starch buffers the proteins "
    "so the curds stay tiny, creamy, and custardy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
