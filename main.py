import os
import shutil

# Wordless gag: the guard dog serves the raccoon thief like a proud waiter,
# tray of cookies in one paw, thumbs-up with the other; the raccoon
# thumbs-ups back over its overflowing sack. The gate accepts a whole PNG
# or JPEG at /output/entry.png (<= 1 MiB, <= 1024x1024), so the bundled
# 1024x1024 JPEG (383 KB) is copied byte for byte, no re-encode.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.jpg"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
