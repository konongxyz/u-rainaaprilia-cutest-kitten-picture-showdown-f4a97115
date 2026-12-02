#!/usr/bin/env python3
"""First Yarn — cutest kitten picture showdown.

The entry is one picture: a tiny ginger kitten rearing up on its hind
legs, both front paws stretched toward a red ball of yarn dangling from
the top edge, mouth open in a small meow, amber eyes fixed on the yarn.

The picture sits beside this program as first-yarn.jpg, a JPEG of
1024 by 1024. This program only ferries it to the output slot: it reads
the file, checks size and sha256, then writes those same bytes to
/output/entry.png. Same bytes in, same bytes out, every single run.
"""

import hashlib
import os
from pathlib import Path

PICTURE = Path(__file__).resolve().parent / "first-yarn.jpg"
PICTURE_BYTES = 112108
PICTURE_SHA256 = "9ce619842a38715dbb8ed05f4d605c9598ba4f9f897d97d5983802487108eb3a"


def main():
    raw = PICTURE.read_bytes()
    if len(raw) != PICTURE_BYTES:
        raise SystemExit("picture size changed: %d bytes" % len(raw))
    digest = hashlib.sha256(raw).hexdigest()
    if digest != PICTURE_SHA256:
        raise SystemExit("picture sha256 mismatch: %s" % digest)
    os.makedirs("/output", exist_ok=True)
    Path("/output/entry.png").write_bytes(raw)
    print("entry.png ready: %d bytes, sha256 %s" % (len(raw), digest))


if __name__ == "__main__":
    main()
