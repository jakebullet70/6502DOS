"""Make a BMX picture, the bitmap format of the Commander X16, from a PNG file.

    python tools/png2bmx.py IN.PNG OUT.BMX [--first N]
    python tools/png2bmx.py IN.PNG OUT.BIN --raw
    python tools/png2bmx.py IN.PNG OUT.BIN --tiles

The PNG has at most 16 colors, 8 bits a channel or 8-bit indexes, and no interlacing. Alpha is dropped.
The BMX has 4 bits a pixel and is not compressed. Its colors go from N in VERA's palette, a multiple of
16, by default 16: colors 0 to 15 are those of the text. VERA has 4 bits for each of red, green and blue,
so two colors of the PNG can become one. Exit status 1 when the PNG cannot be used.

With --raw the file has no header: the pixels, then 2 bytes a color. VLOAD of DOSBASIC takes a whole file, so
it puts such a picture at video address 0. The colors are in the order of their red, green and blue.

With --tiles the file is for a layer of tiles, 16 by 16 pixels: the tiles of the PNG, row by row, then the colors,
then 0 up to a multiple of 512, then a map of 32 by 32 tiles. The map shows the top 240 rows of the PNG, at most
512 pixels wide. What is below them is for other tiles and for sprites.

A BMX file is the header of 32 bytes, 2 bytes a color, then the pixels, row by row:

    0   "BMX"                          10  the number of colors, 0 for 256
    3   the version, 1                 11  the first color
    4   the bits a pixel               12  the place of the pixels in the file, 2 bytes
    5   VERA's color depth, 0 to 3     14  the compression, 0 for none
    6   the width, 2 bytes             15  the color of the border
    8   the height, 2 bytes            16  0 to the end
"""

import argparse
import struct
import sys
import zlib

CHANNELS = {2: 3, 3: 1, 6: 4}       # of a PNG's color type: RGB, indexes, RGBA
MAX_COLORS = 16


def read_png(path):
    """Return the width, the height and the pixels of a PNG, each (red, green, blue)."""
    with open(path, "rb") as source:
        data = source.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("png2bmx: %s is not a PNG file" % path)
    at, packed, colors = 8, b"", []
    while at < len(data):
        size, kind = struct.unpack(">I4s", data[at:at + 8])
        body = data[at + 8:at + 8 + size]
        at += size + 12
        if kind == b"IHDR":
            width, height, depth, color_type, _, _, interlaced = struct.unpack(">IIBBBBB", body)
            if depth != 8 or color_type not in CHANNELS or interlaced:
                sys.exit("png2bmx: the PNG must be RGB or indexed, 8 bits, not interlaced")
        elif kind == b"PLTE":
            colors = [tuple(body[i:i + 3]) for i in range(0, size, 3)]
        elif kind == b"IDAT":
            packed += body
    raw, step = zlib.decompress(packed), CHANNELS[color_type]
    stride, above, pixels = width * step, bytes(width * step), []
    for y in range(height):
        start = y * (stride + 1)
        row = unfilter(raw[start], bytearray(raw[start + 1:start + 1 + stride]), above, step)
        for x in range(0, stride, step):
            pixels.append(colors[row[x]] if color_type == 3 else tuple(row[x:x + 3]))
        above = row
    return width, height, pixels


def unfilter(kind, row, above, step):
    """Undo PNG filter kind on row. above is the row before it, step the bytes a pixel."""
    for i in range(len(row)):
        left = row[i - step] if i >= step else 0
        corner = above[i - step] if i >= step else 0
        up = above[i]
        if kind == 1:
            add = left
        elif kind == 2:
            add = up
        elif kind == 3:
            add = (left + up) // 2
        elif kind == 4:
            guess = left + up - corner
            add = min((left, up, corner), key=lambda value: abs(guess - value))
        else:
            add = 0
        row[i] = (row[i] + add) & 255
    return row


def bmx(width, height, pixels, first):
    """Return the bytes of the BMX file."""
    nibbles = [tuple((channel * 15 + 127) // 255 for channel in pixel) for pixel in pixels]
    colors = sorted(set(nibbles))       # black, when there, is color 0, which VERA shows as its background
    if len(colors) > MAX_COLORS:
        sys.exit("png2bmx: %d colors, and a BMX of 4 bits has %d" % (len(colors), MAX_COLORS))
    if width % 2:
        sys.exit("png2bmx: the width must be even")
    number = {color: n for n, color in enumerate(colors)}
    header = struct.pack("<3sBBBHHBBHBB16x", b"BMX", 1, 4, 2, width, height, len(colors), first,
                         32 + 2 * len(colors), 0, 0)
    palette = b"".join(bytes((green << 4 | blue, red)) for red, green, blue in colors)
    body = bytes(number[nibbles[i]] << 4 | number[nibbles[i + 1]] for i in range(0, len(nibbles), 2))
    return header + palette + body


def tiles(data, width, height, first):
    """Return the file of --tiles, from the BMX file data."""
    if width % 16 or height % 16 or width > 512 or width * height // 256 > 1024:
        sys.exit("png2bmx: --tiles takes a multiple of 16 pixels each way, at most 512 wide and 1024 tiles")
    start, stride, out = 32 + 2 * data[10], width // 2, bytearray()
    for y in range(0, height, 16):
        for x in range(0, stride, 8):
            for row in range(y, y + 16):
                at = start + row * stride + x
                out += data[at:at + 8]
    out += data[32:start]
    out += bytes(-len(out) % 512)
    across = width // 16
    for y in range(32):
        for x in range(32):
            shown = x < across and y < min(height, 240) // 16
            out += struct.pack("<H", first // 16 << 12 | y * across + x if shown else 0)
    return bytes(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("png")
    parser.add_argument("bmx")
    parser.add_argument("--first", type=int, default=16)
    parser.add_argument("--raw", action="store_true")
    parser.add_argument("--tiles", action="store_true")
    arguments = parser.parse_args()
    if arguments.first % 16 or not 0 <= arguments.first <= 240:
        sys.exit("png2bmx: --first is a multiple of 16, 0 to 240")
    width, height, pixels = read_png(arguments.png)
    data = bmx(width, height, pixels, arguments.first)
    count = data[10]
    if arguments.raw:
        start = 32 + 2 * count
        data = data[start:] + data[32:start]
    if arguments.tiles:
        data = tiles(data, width, height, arguments.first)
    with open(arguments.bmx, "wb") as out:
        out.write(data)
    print("%s: %d by %d, %d colors, %d bytes" % (arguments.bmx, width, height, count, len(data)))


if __name__ == "__main__":
    main()
