"""Entry point for the news-image-20261126 bounty.

Writes one deterministic 1024x1024 PNG to /output/entry.png.
No network access at runtime; rendering is done entirely by gen_image.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gen_image import build


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    build(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
