from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-31-greggs.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Greggs started on a [pushbike.]", tease="Delivering eggs...", tag="BEFORE THEY WERE FAMOUS", size=134)


def s2(ctx, t, d):
    year(ctx, t, 1939, "NEWCASTLE", "John Gregg delivers eggs and [yeast...]")


def s3(ctx, t, d):
    words_in(ctx, W_("...door to door, by [bike.]"), LEFT, 480, 110, t, 0.0, stagger=0.07)
    x = -400 + (CX + 400) * ease_out(prog(t, 0.3, 1.1))
    road(ctx, 1420, t, 500)
    bicycle(ctx, x, 1300, 1.1, -t * 6)


def s4(ctx, t, d):
    words_in(ctx, W_("His first shop opened in Gosforth in [1951.]"), LEFT, 460, 96, t, 0.0, stagger=0.06)
    p = pop(t, 0.6, 0.4)
    if p > 0.01:
        ctx.save()
        ctx.translate(CX, 1050)
        ctx.scale(p, p)
        ctx.translate(-CX, -1050)
        shop_front(ctx, CX - 300, 840, 600, 400, "BAKERY", BLUE, 0.8)
        ctx.restore()
    sausage_roll(ctx, CX, 1330 + drop_in(t, 1.4, 800), 0.9, -0.08)
    if t > 2.0:
        label(ctx, "Now it's on almost every UK high street", CX, 1455, 40, INK, ease_out(prog(t, 2.0, 0.3)), BODY, True, center=True)


def s5(ctx, t, d):
    cta(ctx, t, "Best thing at [Greggs?]", ["Sausage roll", "Steak bake", "Vegan roll"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[3] + 1.42, 0.9)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.3, "scrub"), (T[2] + 1.4, "ding")]
       + [(T[3] + 0.6, "pop"), (T[3] + 1.4, "boom"), (T[3] + 2.0, "ding")]
       + CTA_SFX(T[4], 3))
