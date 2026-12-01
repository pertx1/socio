import make_xmas2 as X
from make_xmas2 import *
from PIL import ImageDraw
RRED = (232, 52, 58)
OUT = '/home/user/socio/navidad/ads/'

def struck(im, y, old, new, s_old=110, s_new=210):
    d = ImageDraw.Draw(im)
    fo, fn = font(TITLE, s_old), font(TITLE, s_new)
    wo, wn = d.textlength(old, font=fo), d.textlength(new, font=fn); gap = 50
    x0 = (W - (wo + gap + wn)) / 2; oy = y + (s_new - s_old) * 0.55
    d.text((x0, oy), old, font=fo, fill=SOFT + (230,))
    bb = d.textbbox((x0, oy), old, font=fo); my = (bb[1] + bb[3]) / 2
    d.line([(bb[0] - 8, my + 7), (bb[2] + 8, my - 7)], fill=(255, 255, 255, 255), width=12)
    d.text((x0 + wo + gap, y), new, font=fn, fill=GOLD + (255,))

def sv(im, n):
    p = OUT + f'ad_pack_{n}.jpg'; im.convert('RGB').save(p, quality=92); return p

files = []
im = post_bg(); logo(im, 60)
ribbon_title(im, 200, 'PACK', 190, CREAM)
ctext(im, 400, 'DESKONTUAK', font(TITLE, 140), GOLD)
for key, x, y, s in [('etxea', W/2 - 375, 770, 330), ('bet_horia', W/2 - 125, 800, 300), ('futbol', W/2 + 125, 800, 300), ('hood_gazte', W/2 + 375, 770, 330)]:
    glow_prod(im, key, x, y, s)
ctext(im, 1030, 'Gehiago hartu, gutxiago ordaindu', font(SUB, 56), CREAM)
ctext(im, 1110, 'Olentzerorako · 15a baino lehen', font(SUB, 46), SOFT)
ctext(im, 1230, 'akerra.eus', font(TITLE, 70), GOLD)
files.append(sv(im, 1))

packs = [('2 SUDADERA', '50 €', '45 €', 'Bidalketa doan', [('hood_gazte', -200), ('etxea', 200)]),
         ('SUDADERA + KAMISETA', '40 €', '35 €', None, [('hood_flysch', -200), ('bet_horia', 200)]),
         ('3 KAMISETA', '45 €', '39 €', None, [('kam_gazte', -260), ('bet_horia', 0), ('kam_flysch', 260)])]
for n, (title, old, new, sub, items) in enumerate(packs, start=2):
    im = post_bg(); logo(im, 60)
    ctext(im, 170, title, font(TITLE, 120 if len(title) < 14 else 92), CREAM)
    for key, dx in items:
        glow_prod(im, key, W / 2 + dx, 640, 440 if len(items) == 2 else 330)
    struck(im, 900, old, new)
    if sub: ctext(im, 1140, sub, font(TITLE, 80), CREAM)
    ctext(im, 1250, 'akerra.eus', font(TITLE, 60), SOFT)
    files.append(sv(im, n))

im = post_bg(); logo(im, 60)
ctext(im, 150, 'AZKEN ALEAK', font(SUB, 66), GOLD)
ctext(im, 230, 'Gure Selekzioa', font(TITLE, 130), CREAM)
glow_prod(im, 'futbol', W/2 - 215, 660, 440); glow_prod(im, 'futbol_b', W/2 + 215, 660, 440)
struck(im, 900, '35 €', '25 €')
ctext(im, 1140, 'Sudaderarekin: 45 €', font(SUB, 56), CREAM)
ctext(im, 1250, 'akerra.eus', font(TITLE, 60), SOFT)
files.append(sv(im, 5))

im = post_bg(); logo(im, 60)
ribbon_title(im, 300, 'Olentzerorako', 140, CREAM)
ctext(im, 500, 'eskatu', font(SUB, 76), SOFT)
ctext(im, 600, 'abenduaren 15a', font(TITLE, 150), GOLD)
ctext(im, 780, 'baino lehen', font(SUB, 76), SOFT)
ctext(im, 960, 'Deskontua saskian · koderik ez', font(SUB, 54), CREAM)
ctext(im, 1040, 'Bidalketa doan 45 €-tik', font(SUB, 54), CREAM)
ctext(im, 1200, 'akerra.eus', font(TITLE, 90), GOLD)
files.append(sv(im, 6))
print(files)
