#!/usr/bin/env python3
"""Draws the two app icons. No dependencies: writes PNG bytes directly."""
import struct, zlib

BG = (0x0E, 0x0F, 0x0D)
FG = (0xFF, 0xB0, 0x2E)


def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xFFFFFFFF)


def icon(size):
    cx = cy = size / 2
    r_out = size * 0.30          # glyph stays inside the maskable safe zone
    r_in = size * 0.185
    rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            inside = r_in < d <= r_out or d <= r_in * 0.45   # ring + centre dot = a record mark
            row += bytes(FG if inside else BG)
        rows.append(bytes(row))
    return (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(b''.join(rows), 9))
            + chunk(b'IEND', b''))


for s in (192, 512):
    path = f'icon-{s}.png'
    with open(path, 'wb') as f:
        f.write(icon(s))
    print(path)
