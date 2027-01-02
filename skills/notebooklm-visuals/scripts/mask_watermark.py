#!/usr/bin/env python3
"""Mask (or crop) the 'Gemini Notebook' watermark at the bottom-right of a Studio image.

Usage:
  python3 mask_watermark.py <image.png> [--crop] [--out OUT]

Default: paint the bottom-right corner with the background colour sampled at (5,5).
--crop: cut the bottom 60 px instead.
Writes OUT (default: <name>-clean.png next to the input).
"""
import argparse
from PIL import Image
import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--crop", action="store_true")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    im = Image.open(a.image).convert("RGB")
    W, H = im.size
    if a.crop:
        im = im.crop((0, 0, W, H - 60))
    else:
        arr = np.array(im)
        bg = tuple(int(x) for x in arr[5, 5])
        # watermark zone measured on 1530x2720: x 1300..W, y H-60..H
        arr[H - 60:H, 1300:W] = bg
        im = Image.fromarray(arr)
    out = a.out or (a.image.rsplit(".", 1)[0] + "-clean.png")
    im.save(out)
    print("wrote", out, im.size)


if __name__ == "__main__":
    main()
