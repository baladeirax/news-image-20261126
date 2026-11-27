"""News-image entry for 26 November 2026.

The front page was rendered at build time and is bundled with this
program as entry.png. This script only places that finished image in
the grader's output directory, using nothing but the standard library.
No rendering, no fonts, no network.
"""

import hashlib
import os
import shutil
import sys

OUTPUT_NAME = "entry.png"
EXPECTED_SHA256 = "c36ab95737e57d43c1f0a47e105067194748acc3711d00d5363ae425e1e0e0ca"


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, OUTPUT_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, OUTPUT_NAME)

    if not os.path.isfile(source):
        return fail(f"bundled image not found: {source}")
    if file_sha256(source) != EXPECTED_SHA256:
        return fail("bundled image failed its checksum")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    if file_sha256(target) != EXPECTED_SHA256:
        return fail("copied image failed its checksum")

    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes, sha256 {EXPECTED_SHA256[:12]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
