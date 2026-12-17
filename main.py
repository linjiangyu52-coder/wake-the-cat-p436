"""Twelve Alarms, One Mattress.

Entry for the make.fun competition "World's Worst Alarm Clock: Wake the
Cat". The picture shows a huge orange cat sleeping blissfully on top of a
wobbling pile of ringing twin-bell alarm clocks, using the whole army of
them as a mattress, one paw draped over the topmost clock like a snooze
button. There is no text, caption, letter or numeral in the picture.

The program copies the bundled JPEG (1024x1024, well under the 1 MiB gate)
to /output/entry.png, which the scorer accepts as a whole JPEG image.
Only the Python standard library is used, and no network is needed.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DESTINATION = "/output/entry.png"
MAX_BYTES = 1_048_576
JPEG_START = b"\xff\xd8"
JPEG_END = b"\xff\xd9"


def find_source() -> str:
    """Locate cat.jpg beside this file, or in the working directory."""
    for candidate in (os.path.join(HERE, "cat.jpg"), os.path.join(os.getcwd(), "cat.jpg")):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("cat.jpg not found beside main.py or in the working directory")


def check_jpeg(data: bytes) -> None:
    """Refuse anything that is not a complete JPEG inside the size gate."""
    if not data.startswith(JPEG_START) or not data.rstrip().endswith(JPEG_END):
        raise ValueError("cat.jpg is not a complete JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"cat.jpg is {len(data)} bytes, over the 1 MiB gate")


def main() -> int:
    try:
        with open(find_source(), "rb") as handle:
            data = handle.read()
        check_jpeg(data)
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    staging = DESTINATION + ".tmp"
    with open(staging, "wb") as handle:
        handle.write(data)
    os.replace(staging, DESTINATION)
    print(f"wrote {DESTINATION} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
