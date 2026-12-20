#!/usr/bin/env python3
"""Local picture for the race loading screen.

The top screen shown while a race loads is cooked from
assets/loading-screen/background.png (tools/cook_loading_picture.py). The build
makes that file from the disc's opening movie (tools/make_loading_sources.py)
and leaves an existing one alone. This script fits any picture into the 800x480
layout (the picture fills rows 40..400 between two black bands, under the logo
and "LOADING...") and puts it in one of two places:

    python3 tools/set_loading_background.py my-picture.jpg              # shown on about 1 race load in 10
    python3 tools/set_loading_background.py my-picture.jpg --always     # replaces the usual picture every time
    python3 tools/set_loading_background.py my-picture.jpg --fit cover  # fill the width and crop (any mode)
    python3 tools/set_loading_background.py --reset                     # back to the disc's frame only

By default the picture goes to assets/loading-screen/alt-background.png: the
game then has two pictures, the usual one and yours, and picks yours at random
for roughly one race load in ten (RaceLoadingPicture, src/loading_screen.cpp).

assets/ is not tracked by Git, so the picture stays on your computer: it is not
part of any commit, and builds that contain it are for you alone, not for
releases. The cooked race-*.bin files are deleted so the next build cooks the
picture again (the later menu archive step then reruns by itself).
"""
import argparse
import sys
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
# Same paths and band rows as cook_loading_picture.py (SOURCES, OUT) and
# make_loading_sources.py (TOP_BAND, BOTTOM_BAND).
SOURCES = ROOT / 'assets/loading-screen'
OUT = ROOT / 'sd-card/3ds/mkw-3ds/loading'
TOP_BAND, BOTTOM_BAND = 40, 400
WIDTH, HEIGHT = 800, 480


def fitted(source, fit):
    box = (WIDTH, BOTTOM_BAND - TOP_BAND)
    image = ImageOps.exif_transpose(source).convert('RGB')
    scale = (max if fit == 'cover' else min)(box[0] / image.width, box[1] / image.height)
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    image = image.resize(size, Image.Resampling.LANCZOS)
    left, top = (box[0] - size[0]) // 2, (box[1] - size[1]) // 2
    if fit == 'cover':
        image = image.crop((-left, -top, -left + box[0], -top + box[1]))
        left = top = 0
    canvas = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))
    canvas.paste(image, (left, TOP_BAND + top))
    return canvas


def forget_cooked():
    for old in OUT.glob('race-*.bin'):
        old.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('image', nargs='?', type=Path, help='the picture to show while a race loads')
    parser.add_argument('--fit', choices=('contain', 'cover'), default='contain',
                        help='contain: the whole picture with black bars (default); cover: fill the width and crop')
    parser.add_argument('--always', action='store_true',
                        help='replace the usual picture on every load instead of showing yours on about 1 in 10')
    parser.add_argument('--reset', action='store_true', help="remove both pictures: the build uses the disc's frame again")
    args = parser.parse_args()
    target = SOURCES / ('background.png' if args.always else 'alt-background.png')
    if args.reset:
        for name in ('background.png', 'alt-background.png'):
            (SOURCES / name).unlink(missing_ok=True)
        forget_cooked()
        print('race loading picture: overrides removed; the next build makes it from the disc')
        return 0
    if not args.image:
        parser.error('give a picture, or --reset')
    if not args.image.is_file():
        print(f'no such file: {args.image}', file=sys.stderr)
        return 1
    try:
        source = Image.open(args.image)
        source.load()
    except OSError as error:
        print(f'cannot read {args.image}: {error}', file=sys.stderr)
        return 1
    SOURCES.mkdir(parents=True, exist_ok=True)
    fitted(source, args.fit).save(target)
    forget_cooked()
    if args.always:
        (SOURCES / 'alt-background.png').unlink(missing_ok=True)   # one source of truth
    when = 'every race load' if args.always else 'about 1 race load in 10'
    print(f'race loading picture: {target.relative_to(ROOT)} written ({args.fit}), shown on {when}; rebuild to cook it')
    return 0


if __name__ == '__main__':
    sys.exit(main())
