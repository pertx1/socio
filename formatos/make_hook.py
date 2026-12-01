"""Test reels: product + price in the very first frame."""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
import make2 as m
import audio
import make_xmas as X
from make_xmas import W, WHITE, GREY, RED, TITLE, SUB, font, text_c, logo, out_cubic, ease
H, FPS = 1920, 30
OUT = '/home/user/socio/formatos'
X.PROD['bet_urdina'] = X.trim('img/kam_bet_urdina.png', 900)
X.PROD['bet_zuria'] = X.trim('img/kam_bet_zuria.png', 900)

def put(im, key, cx, cy, size, sc=1.0):
    X.put(im, key, cx, cy, int(size * sc))

def struck(im, y, old, new, s_old=130, s_new=260):
    d = ImageDraw.Draw(im)
    fo, fn = font(TITLE, s_old), font(TITLE, s_new)
    wo, wn = d.textlength(old, font=fo), d.textlength(new, font=fn); gap = 50
    x0 = (W - (wo + gap + wn)) / 2; oy = y + (s_new - s_old) * 0.55
    d.text((x0, oy), old, font=fo, fill=GREY + (255,))
    bb = d.textbbox((x0, oy), old, font=fo); my = (bb[1] + bb[3]) / 2
    d.line([(bb[0] - 8, my + 7), (bb[2] + 8, my - 7)], fill=RED + (255,), width=14)
    d.text((x0 + wo + gap, y), new, font=fn, fill=WHITE + (255,))

def pop(u, d=0.15, s=0.2): return 1 + s - s * out_cubic(min(1, u / d))

# ---------------- A: Betirako Argia 15 €
def bet(t):
    im = X.canvas(H, int(t * FPS)); logo(im, 110)
    fx = dict(flash=0.0, shake=0.0)
    if t < 2.4:  # frame 0: product + price immediately
        put(im, 'kam_betirako', W / 2, 760, 900, pop(t, 0.12, 0.08))
        text_c(im, 1240, '15 €', font(TITLE, 300), WHITE)
        text_c(im, 1560, 'Aitona-amonei oparitzeko', font(SUB, 66), WHITE, ease((t - 0.3) / 0.2))
        text_c(im, 230, 'BETIRAKO ARGIA', font(TITLE, 120), RED)
    elif t < 5.0:
        lt = t - 2.4; keys = ['bet_urdina', 'bet_zuria', 'kam_betirako']
        k = min(2, int(lt / 0.85)); u = lt - k * 0.85
        put(im, keys[k], W / 2, 800, 900, pop(u, 0.12, 0.1))
        text_c(im, 230, ['Urdina', 'Zuria', 'Horia'][k], font(TITLE, 140), WHITE)
        text_c(im, 1320, 'Gure aitona-amonak,', font(TITLE, 100), WHITE)
        text_c(im, 1450, 'gure betirako argia.', font(TITLE, 100), WHITE)
        if u < 0.06: fx['flash'] = 0.4
    else:
        lt = t - 5.0
        for i, k in enumerate(['bet_urdina', 'kam_betirako', 'bet_zuria']):
            put(im, k, W / 2 + (i - 1) * 330, 700, 440)
        struck(im, 1000, '45 €', '39 €')
        text_c(im, 1330, '3 kamiseta', font(TITLE, 120), WHITE, 1, pop(lt))
        text_c(im, 1500, 'Idatzi OPARIA · akerra.eus', font(SUB, 58), GREY, ease((lt - 0.4) / 0.3))
        if lt < 0.1: fx['flash'] = 0.4; fx['shake'] = 12 * (1 - lt / 0.1)
    return im.convert('RGB'), fx
BET_T = 8.0
BET_EV = [('boom', 0.0), ('kick', 0.6), ('whoosh', 2.3), ('tick', 2.4), ('kick', 3.25), ('kick', 4.1), ('whoosh', 4.9), ('boom', 5.0), ('kick', 6.0), ('kick', 7.0)]

# ---------------- B: 2 sudadera 45 €
PAIRS = [('gaztelugatxe', 'etxea'), ('flysch', 'oma'), ('etxea', 'ujue')]
def pack(t):
    im = X.canvas(H, int(t * FPS)); logo(im, 110)
    fx = dict(flash=0.0, shake=0.0)
    if t < 2.4:
        put(im, 'gaztelugatxe', W / 2 - 240, 760, 560, pop(t, 0.12, 0.08))
        put(im, 'etxea', W / 2 + 240, 760, 560, pop(t, 0.12, 0.08))
        text_c(im, 230, '2 SUDADERA', font(TITLE, 150), WHITE)
        struck(im, 1150, '50 €', '45 €')
        text_c(im, 1530, 'Bidalketa doan 🚚'.replace(' 🚚', ''), font(TITLE, 100), RED, ease((t - 0.3) / 0.2))
    elif t < 5.0:
        lt = t - 2.4; k = min(2, int(lt / 0.85)); u = lt - k * 0.85
        a, b = PAIRS[k]
        put(im, a, W / 2 - 240, 800, 560, pop(u, 0.12, 0.1)); put(im, b, W / 2 + 240, 800, 560, pop(u, 0.12, 0.1))
        text_c(im, 230, 'Zuk aukeratu', font(TITLE, 140), WHITE)
        text_c(im, 1350, '2 sudadera · 45 €', font(TITLE, 120), WHITE)
        if u < 0.06: fx['flash'] = 0.4
    else:
        lt = t - 5.0
        text_c(im, 520, 'Deskontua', font(TITLE, 170), WHITE, 1, pop(lt))
        text_c(im, 720, 'saskian', font(TITLE, 170), WHITE, 1, pop(lt - 0.15) if lt > 0.15 else 1.2)
        text_c(im, 960, 'Koderik ez', font(SUB, 70), GREY, ease((lt - 0.3) / 0.2))
        text_c(im, 1150, 'Bidalketa doan', font(TITLE, 120), RED, ease((lt - 0.5) / 0.2))
        text_c(im, 1400, 'Idatzi OPARIA · akerra.eus', font(SUB, 58), WHITE, ease((lt - 0.8) / 0.3))
        if lt < 0.1: fx['flash'] = 0.4; fx['shake'] = 12 * (1 - lt / 0.1)
    return im.convert('RGB'), fx
PACK_T = 8.0
PACK_EV = BET_EV

def render(name, T, fn, ev):
    wav = f'/tmp/claude-0/-home-user-socio/d086562d-f6c9-55a4-974f-24dba32d8cd4/scratchpad/_{name}.wav'
    audio.build(T, ev, wav)
    out = os.path.join(OUT, name + '.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)):
        img, fx = fn(i / FPS)
        p.stdin.write(m.finish(img, i, fx['flash'], fx['shake']))
    p.stdin.close(); p.wait(); os.remove(wav); return out

if __name__ == '__main__':
    w = sys.argv[1]
    if w == 'stills':
        tiles = [bet(0)[0], bet(3)[0], bet(6)[0], pack(0)[0], pack(3)[0], pack(6)[0]]
        s = Image.new('RGB', (270 * 6, 480))
        for j, a in enumerate(tiles): s.paste(a.resize((270, 480)), (j * 270, 0))
        s.save('../hook_stills.jpg')
    elif w == 'bet': print(render('hook_betirako_15', BET_T, bet, BET_EV))
    elif w == 'pack': print(render('hook_2sudadera_45', PACK_T, pack, PACK_EV))
