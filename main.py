import os
import struct

# World's Worst Alarm Clock: caption-free 1024x1024 PNG, at most 1 MiB.
# The picture ships in the repo as entry.png; this program verifies the
# PNG header and dimensions, then copies the bytes unchanged to output.
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "entry.png"), "rb") as f:
    data = f.read()

assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
assert data[12:16] == b"IHDR", "first chunk must be IHDR"
width, height = struct.unpack(">II", data[16:24])
assert (width, height) == (1024, 1024), (width, height)
assert len(data) <= 1048576, len(data)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.png"), "wb") as f:
    f.write(data)
print(width, "x", height, len(data), "bytes")
