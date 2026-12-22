"""Décor d'essai : une cour d'armes au crépuscule. Fond bleu violet, peu contrasté, pour que le rouge et l'acier ressortent. Lieu sans nom, hors histoire."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
import scene as C
LARGE, HAUT, SOL = 420, 180, 146                              # monde plus large que l'écran : la caméra peut glisser
BRASEROS, BANNIERES = (74, 346), (130, 210, 290)


def _bandes(d, y0, y1, couleurs, l):
    for k, c in enumerate(couleurs): d.rectangle((0, y0 + (y1 - y0) * k // len(couleurs), l, y0 + (y1 - y0) * (k + 1) // len(couleurs)), fill=c)


def fixes():
    """Trois plans fixes : ciel et montagnes (lointain), mur (milieu), sol (plan des personnages)."""
    r = random.Random(4); ciel = Image.new('RGBA', (LARGE, HAUT)); d = ImageDraw.Draw(ciel)
    _bandes(d, 0, 96, ['#231f45', '#2b2550', '#392c5c', '#4b3566', '#63406c', '#7f4d6e', '#9c5e6e', '#b87470'], LARGE)
    for y, c, h, p in ((70, '#54406e', 20, 47), (84, '#3f3563', 15, 31)):
        pts = [(x, y - h * abs(math.sin(x / p) * .7 + .4 * math.sin(x / p * 2.7 + y))) for x in range(0, LARGE + 1, 3)]
        d.polygon([(0, 130)] + pts + [(LARGE, 130)], fill=c)
    for i in range(6):
        x, y, l = r.randrange(LARGE), 18 + r.randrange(40), 24 + r.randrange(40); d.rectangle((x, y, x + l, y + 1), fill='#6b4a72'); d.rectangle((x + 7, y - 1, x + l - 12, y - 1), fill='#8a5c76')
    mur = Image.new('RGBA', (LARGE, HAUT)); d = ImageDraw.Draw(mur)
    d.rectangle((0, 84, LARGE, 128), fill='#3a3658')
    for x in range(-4, LARGE, 22): d.rectangle((x, 76, x + 12, 84), fill='#3a3658'); d.line((x, 76, x + 12, 76), fill='#5a5276')
    d.line((0, 84, LARGE, 84), fill='#544c70')
    for j in range(6):
        for x in range(-10 + j % 2 * 9, LARGE, 18):
            y = 87 + j * 7; d.rectangle((x, y, x + 16, y + 5), fill=r.choice(['#3d395c', '#403c60', '#383455', '#3b3759'])); d.line((x, y, x + 16, y), fill='#4a4569')
    d.rectangle((0, 124, LARGE, 129), fill='#2a2745')
    sol = Image.new('RGBA', (LARGE, HAUT)); d = ImageDraw.Draw(sol)
    d.rectangle((0, 129, LARGE, HAUT), fill='#4b435f'); d.line((0, 129, LARGE, 129), fill='#38334f')
    y, h = 130, 4
    while y < HAUT:                                            # dalles de plus en plus hautes vers nous
        w = 16 + 5 * h; x = -r.randrange(w)
        while x < LARGE:
            d.rectangle((x, y, x + w - 2, y + h - 2), fill=r.choice(['#554c69', '#51486484'[:7], '#5a506d', '#4f4662'])); d.line((x, y, x + w - 2, y), fill='#655a77'); x += w
        y += h; h += 2
    for x in BRASEROS:
        d.rectangle((x - 1, 118, x + 1, 138), fill='#1f1c30'); d.polygon([(x - 7, 112), (x + 7, 112), (x + 4, 119), (x - 4, 119)], fill='#2b2740'); d.line((x - 7, 112, x + 7, 112), fill='#8a6a5a'); d.line((x - 5, 139, x + 5, 139), fill='#1f1c30')
    return [np.array(i) for i in (ciel, mur, sol)]


def banniere(a, x, y, t, vent):
    """Bannière accrochée en haut : l'onde descend et grandit vers le bas (période 1,6 s)."""
    for j in range(34):
        dx = round((.4 + 2.2 * vent) * (j / 34) ** 1.4 * math.sin(j / 5.5 - 2 * math.pi * t / 1600))
        for i in range(-6, 7):
            if j > 29 and abs(i) < j - 29: continue
            l = math.sin(j / 5.5 - 2 * math.pi * t / 1600 + i / 4)
            C._pt(a, x + i + dx, y + j, (142, 108, 74) if abs(i) == 6 else (112, 40, 62) if l > .35 else (92, 32, 56) if l > -.5 else (74, 26, 50))


def flamme(a, x, y, t, graine):
    for i in range(-5, 6):
        h = (10 - abs(i) * 1.7) * (1 + .3 * math.sin(t / 90 + i * 1.3 + graine) + .2 * math.sin(t / 53 + i * 2.1))
        for j in range(int(h)): e = j / max(h, 1); C._pt(a, x + i, y - j, C.FEU[5 if e < .3 and abs(i) < 3 else 4 if e < .55 else 3 if e < .8 else 2])


_F = None
def dessiner(t, camera, large, vent, anime=True):
    """Décor vu par la caméra (son bord gauche dans le monde) : le lointain bouge moins que le sol."""
    global _F
    _F = _F or fixes(); a = np.zeros((HAUT, large, 3)); pierre = np.zeros((HAUT, large), bool); milieu = (LARGE - large) // 2; t2 = t if anime else 0
    for im, k in zip(_F, (.15, .7, 1)):
        o = round(milieu + (camera - milieu) * k); m = C.poser(a, im[:, max(0, o):max(0, o) + large], 0, 0)
        if k > .15: pierre |= m
        if k == .7:
            for x in BANNIERES: banniere(a, x - o, 88, t2, vent if anime else 0)
    for n, x in enumerate(BRASEROS):
        f = .34 + .05 * math.sin(t2 / 130 + n) + .04 * math.sin(t2 / 47 + 2 * n); C.lumiere(a, x - camera, 108, 66, (170, 84, 30), f, 5, pierre, 7); flamme(a, x - camera, 111, t2, n)
    return a, pierre


def braises(a, t, camera, vent):
    """Particules d'ambiance portées par le vent, devant les personnages, rares."""
    r = random.Random(9)
    for i in range(16):
        x = (r.random() * 460 + t * (.012 + .02 * r.random()) * (1 + vent)) % 460 - 20 - camera; y = 60 + 100 * r.random() + 5 * math.sin(t / 400 + i) - (t * .008) % 30
        if (t // 90 + i) % 5: C._pt(a, x, y, C.FEU[3 if i % 3 else 4])
