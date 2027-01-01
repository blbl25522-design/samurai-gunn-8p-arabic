# Build a GameMaker sprite-font atlas: original Latin glyphs (chars 32..94) + Arabic
# presentation forms needed by the translations. Writes exp/arfont.png + exp/arfont.json
import json, sys
from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display

H = 14          # glyph cell height
BASE = 10       # Arabic baseline row (Latin caps sit on rows 1..7)
SIZE = int(sys.argv[1]) if len(sys.argv) > 1 else 11
FONT = ImageFont.truetype('C:/Windows/Fonts/tahomabd.ttf', SIZE)

def vis(s):
    return get_display(arabic_reshaper.reshape(s), base_dir='R')

def arabic_chars(strings):
    cs = set()
    for s in strings:
        for c in s:
            if ord(c) > 127:
                cs.add(c)
    return sorted(cs)

def render_ar(c):
    asc, desc = FONT.getmetrics()
    w = max(1, round(FONT.getlength(c)))
    im = Image.new('L', (w + 8, H + 8), 0)
    d = ImageDraw.Draw(im); d.fontmode = '1'
    # draw so that the font baseline lands on BASE (+4 margin)
    d.text((4, 4 + BASE - asc), c, font=FONT, fill=255)
    bb = im.getbbox()
    if bb is None:
        return Image.new('RGBA', (w, H), (0, 0, 0, 0))
    # keep the advance box [4, 4+w) but extend to ink if it overflows
    x0 = min(4, bb[0]); x1 = max(4 + w, bb[2])
    crop = im.crop((x0, 4, x1, 4 + H))
    out = Image.new('RGBA', crop.size, (0, 0, 0, 0))
    out.putalpha(crop)
    rgba = Image.new('RGBA', crop.size, (255, 255, 255, 0))
    rgba.putalpha(crop)
    return rgba

def main():
    tr = json.load(open('artr.json', encoding='utf-8'))
    strings = [vis(v) for v in tr['vis'].values()]
    strings += [vis(v) for v in tr.get('extra', [])]
    glyphs = []
    # Latin from the original font sprite (8x8), shifted to rows 0..7
    for i in range(63):
        g = Image.open(f'exp/spr_font_{i}.png').convert('RGBA')
        cell = Image.new('RGBA', (4 if i == 0 else 8, H), (0, 0, 0, 0))
        if i: cell.paste(g, (0, 2))
        glyphs.append((chr(32 + i), cell))
    for c in arabic_chars(strings):
        glyphs.append((c, render_ar(c)))
    # invisible anchor pixels so bbox == advance box
    out = []
    for c, g in glyphs:
        px = g.load()
        w = g.width
        for x in (0, w - 1):
            if px[x, H - 1][3] == 0:
                px[x, H - 1] = (255, 255, 255, 1)
        out.append((c, g))
    # pack in rows
    AW = 1024
    x = y = 0; rowh = H + 2
    rects = []
    for c, g in out:
        if x + g.width + 2 > AW:
            x = 0; y += rowh
        rects.append((x, y, g.width, H))
        x += g.width + 2
    AH = y + rowh
    atlas = Image.new('RGBA', (AW, AH), (0, 0, 0, 0))
    for (c, g), r in zip(out, rects):
        atlas.paste(g, (r[0], r[1]))
    atlas.save('exp/arfont.png')
    json.dump({'h': H, 'map': ''.join(c for c, _ in out),
               'rects': rects, 'maxw': max(r[2] for r in rects)},
              open('exp/arfont.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(out), 'glyphs, atlas', AW, AH)

if __name__ == '__main__':
    main()
