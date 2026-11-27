"""Entry for make.fun "news-image-20261126".

Copies the front-page image to /output/entry.png.
Standard library only, no network, deterministic: every run writes
the same bytes. The source is checked against the competition's
1 MiB cap before copying, and the copy is verified byte for byte
afterwards, so a truncated or oversized file fails loudly instead
of silently entering an invalid entry.
"""

import hashlib
import os
import shutil

MAX_BYTES = 1_048_576

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    if os.path.getsize(SRC) > MAX_BYTES:
        raise ValueError(
            f"entry.png is {os.path.getsize(SRC)} bytes, over the 1 MiB cap"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if _sha256(dst) != _sha256(SRC):
        raise ValueError("entry.png copy failed verification")


if __name__ == "__main__":
    main()
