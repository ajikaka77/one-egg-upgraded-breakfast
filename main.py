"""Make.fun competition entry: "One Egg, One Seriously Upgraded Breakfast".

This entry delivers a single cooking tip as a plain-text file. It explains how
adding a cornstarch slurry to beaten eggs and scrambling them low and slow
keeps the curds small, creamy, and custardy. The script is stdlib-only and
deterministic, and it writes its output atomically so the file is never left
in a partially written state.
"""

import os
import tempfile

# Entry line for the "One Egg, One Seriously Upgraded Breakfast" bounty.
LINE = (
    "Whisk a teaspoon of cornstarch slurry into the beaten egg, "
    "then scramble low and slow: the starch buffers the proteins "
    "so the curds stay tiny, creamy, and custardy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created:
        os.chmod(out_dir, 0o755)
    out_path = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.replace(tmp_path, out_path)
        os.chmod(out_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
