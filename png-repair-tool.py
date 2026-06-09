import struct
import zlib

with open("image.png", "rb") as f:
    data = bytearray(f.read())

# Restore height
data[20:24] = struct.pack(">I", 880)

# Recalculate CRC
crc = zlib.crc32(data[12:29]) & 0xffffffff
data[29:33] = struct.pack(">I", crc)

with open("image.png", "wb") as f:
    f.write(data)
