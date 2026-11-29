#!/usr/bin/env python3
"""Redraw RunCat365's 32px parrot as crisp 43x36 frames for RunCat Neo.

Usage: python3 redraw.py SOURCE_DIR [OUTPUT_DIR]
SOURCE_DIR holds light_parrot_0.ico ... light_parrot_9.ico from RunCat365 (see README).
"""
import sys
from pathlib import Path

from PIL import Image

FRAMES = 10
CROP = (0, 3, 32, 30)  # one box shared by every frame, so the headbang survives
SIZE = (43, 36)        # RunCat Neo frames must be exactly 36px tall
PREVIEW_SCALE = 5


def epx2x(src):
    """EPX / Scale2x: double a 1-bit mask, rounding off the stair-steps."""
    w, h = src.size
    px = src.load()
    out = Image.new("L", (w * 2, h * 2))
    q = out.load()

    def at(x, y):
        return px[min(max(x, 0), w - 1), min(max(y, 0), h - 1)]

    for y in range(h):
        for x in range(w):
            up, right, left, down = at(x, y - 1), at(x + 1, y), at(x - 1, y), at(x, y + 1)
            r = [at(x, y)] * 4
            if left == up and left != down and up != right:
                r[0] = up
            if up == right and up != left and right != down:
                r[1] = right
            if down == left and down != right and left != up:
                r[2] = left
            if right == down and right != up and down != left:
                r[3] = down
            q[2 * x, 2 * y], q[2 * x + 1, 2 * y] = r[0], r[1]
            q[2 * x, 2 * y + 1], q[2 * x + 1, 2 * y + 1] = r[2], r[3]
    return out


def redraw(mask):
    """4x with EPX, then 3:1 down by majority vote: no gray edges."""
    big = epx2x(epx2x(mask))
    canvas = Image.new("L", (SIZE[0] * 3, SIZE[1] * 3))
    canvas.paste(big, (0, 0))
    return canvas.resize(SIZE, Image.BOX).point(lambda v: 255 if v >= 128 else 0)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "frames")
    out.mkdir(parents=True, exist_ok=True)

    preview = []
    big = (SIZE[0] * PREVIEW_SCALE, SIZE[1] * PREVIEW_SCALE)
    for i in range(FRAMES):
        mask = Image.open(src / f"light_parrot_{i}.ico").convert("RGBA").getchannel("A").crop(CROP)
        frame = Image.new("RGBA", SIZE, (0, 0, 0, 255))
        frame.putalpha(redraw(mask))
        frame.save(out / f"parrot-frame-{i}.png")

        card = Image.new("RGB", (big[0] + 40, big[1] + 40), "white")
        zoom = frame.resize(big, Image.NEAREST)
        card.paste(zoom, (20, 20), zoom)
        preview.append(card)
    preview[0].save(out.parent / "preview.gif", save_all=True,
                    append_images=preview[1:], duration=70, loop=0)


if __name__ == "__main__":
    main()
