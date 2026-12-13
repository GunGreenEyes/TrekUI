#!/usr/bin/env python3
"""Files the companion apps' store screenshots (from scripts/capture/store-shots.ps1) into the Play listing.

    python -I scripts/release/fill-store-shots.py                 # every kind found under assets/store-shots/
    python -I scripts/release/fill-store-shots.py --launcher-fold assets/pixel_fold-api37.0

    assets/store-shots/<kind>/<app>/<NN>-<name>.png  ->  fastlane/metadata/<app>/android/en-US/images/<folder>/NN.png

  phone     -> phoneScreenshots      padded with black (the TrekUI background) to at most 1:1.95, Play's 2:1 limit
  tablet7   -> sevenInchScreenshots  as captured (within Play's limits)
  tablet10  -> tenInchScreenshots    as captured
  fold      -> foldableScreenshots   unfolded inner screens padded alternately to 1:1 and 4:3 (Play wants at
                                     least one of each), the folded outer screen (90-outer) padded to 10:16

  --launcher-fold DIR  also builds the launcher's foldableScreenshots from an emulator capture folder of the
                       Pixel Fold (the instrumented scenarios' PNGs) plus its first phone screenshot as the
                       outer screen.
Each target folder's PNGs are replaced. Every side ends between 960 and 3840 px. Needs Pillow.
"""
import argparse
import glob
import os
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow is required: python -m pip install pillow')

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FOLDERS = {'phone': 'phoneScreenshots', 'tablet7': 'sevenInchScreenshots', 'tablet10': 'tenInchScreenshots',
           'fold': 'foldableScreenshots'}
MAX_SIDE, MIN_FOLD_SIDE = 3840, 960


def pad(img, ratio_w, ratio_h):
    """Pads with black, centred, to exactly ratio_w:ratio_h (never crops)."""
    w, h = img.size
    tw = max(w, round(h * ratio_w / ratio_h))
    th = max(h, round(tw * ratio_h / ratio_w))
    tw = round(th * ratio_w / ratio_h)
    out = Image.new('RGB', (tw, th), (0, 0, 0))
    out.paste(img.convert('RGB'), ((tw - w) // 2, (th - h) // 2))
    return out


def limit(img, min_side=320):
    w, h = img.size
    s = min(1.0, MAX_SIDE / max(w, h))
    if min(w, h) * s < min_side:
        s = min_side / min(w, h)
    return img if s == 1.0 else img.resize((round(w * s), round(h * s)), Image.LANCZOS)


def phone(img):
    w, h = img.size
    if max(w, h) / min(w, h) <= 1.95:
        return img
    return pad(img, 1, 1.95) if h > w else pad(img, 1.95, 1)


def write(app, folder, images):
    dest = os.path.join(ROOT, 'fastlane', 'metadata', app, 'android', 'en-US', 'images', folder)
    os.makedirs(dest, exist_ok=True)
    for old in glob.glob(os.path.join(dest, '*.png')) + glob.glob(os.path.join(dest, '*.jpg')):
        os.remove(old)
    for i, img in enumerate(images[:8], 1):
        img.save(os.path.join(dest, f'{i:02d}.png'), optimize=True)
    print(f'{app}/{folder}: {len(images[:8])} -> ' + ', '.join(sorted({'%dx%d' % im.size for im in images[:8]})))


def fold_set(inner, outer):
    """Inner screens alternately 1:1 and 4:3 (landscape), the outer screen(s) 10:16 portrait, at most 8."""
    out = []
    for i, img in enumerate(inner[:7]):
        out.append(limit(pad(img, 1, 1) if i % 2 == 0 else pad(img, 4, 3), MIN_FOLD_SIDE))
    for img in outer[:max(1, 8 - len(out))]:
        out.append(limit(pad(img, 10, 16), MIN_FOLD_SIDE))
    return out[:8]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--shots', default=os.path.join(ROOT, 'assets', 'store-shots'))
    ap.add_argument('--launcher-fold', default='')
    a = ap.parse_args()

    for kind, folder in FOLDERS.items():
        for app_dir in sorted(glob.glob(os.path.join(a.shots, kind, '*'))):
            app = os.path.basename(app_dir)
            files = sorted(glob.glob(os.path.join(app_dir, '*.png')))
            if not files:
                continue
            imgs = [Image.open(f) for f in files]
            if kind == 'phone':
                write(app, folder, [limit(phone(i)) for i in imgs if '90-outer' not in i.filename])
            elif kind == 'fold':
                inner = [i for i in imgs if '90-outer' not in i.filename]
                outer = [i for i in imgs if '90-outer' in i.filename]
                write(app, folder, fold_set(inner, outer))
            else:
                write(app, folder, [limit(i) for i in imgs])

    if a.launcher_fold:
        prefer = ['interfaceRenders-COMMAND-', 'interfaceRenders-IMPERIAL-', 'interfaceRenders-COLLECTIVE-',
                  'interfaceRenders-CLASSIC_CONSOLE', 'interfaceRenders-NEXT_CONSOLE', 'drawerOpensAndListsApps-COMMAND-']
        found = []
        for key in prefer:
            m = sorted(f for f in glob.glob(os.path.join(a.launcher_fold, '**', '*.png'), recursive=True) if key in os.path.basename(f))
            if m:
                found.append(Image.open(m[0]))
        phone_dir = os.path.join(ROOT, 'fastlane', 'metadata', 'launcher', 'android', 'en-US', 'images', 'phoneScreenshots')
        outer = [Image.open(f) for f in sorted(glob.glob(os.path.join(phone_dir, '*.png')))[:1]]
        if found:
            write('launcher', 'foldableScreenshots', fold_set(found, outer))
        else:
            print('no launcher fold captures found in', a.launcher_fold)


if __name__ == '__main__':
    main()
