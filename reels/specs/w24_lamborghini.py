from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-24-lamborghini.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.2, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Lamborghini made [tractors] first.", tease="Then came a row with Ferrari...", tag="BEFORE THEY WERE FAMOUS", size=128)


def s2(ctx, t, d):
    year(ctx, t, 1948, "ITALY", "Ferruccio Lamborghini starts building [tractors.]")


def s3(ctx, t, d):
    words_in(ctx, W_("He built them from old military [parts.]"), LEFT, 480, 100, t, 0.0, stagger=0.06)
    x = -400 + (CX + 60 + 400) * ease_out(prog(t, 0.3, 1.0))
    road(ctx, 1300, t, 300)
    tractor(ctx, x, 1280, 1.15, ORANGE, -t * 3)
    if t > 1.6:
        label(ctx, "By the 1960s: 25+ tractors a day", CX, 1475, 46, INK, ease_out(prog(t, 1.6, 0.3)), BODY, True, center=True)


def s4(ctx, t, d):
    words_in(ctx, W_("His Ferrari kept breaking down. So in 1963 he built his [own.]"), LEFT, 440, 92, t, 0.0, stagger=0.05)
    x = W + 500 - (W + 500 - CX) * ease_out(prog(t, 0.9, 0.8))
    road(ctx, 1380, t, 900)
    sports_car(ctx, x, 1360, 1.2, YELLOW, t * 4)
    stamp(ctx, t, 1.9, "SUPERCAR", CX, 1000, size=110, rot=-0.12)


def s5(ctx, t, d):
    cta(ctx, t, "Tractor or [supercar?]", ["Tractor", "Supercar", "Both obviously"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[3] + 1.92, 1.0)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.3, "scrub"), (T[2] + 1.6, "ding")]
       + [(T[3] + 0.9, "whoosh"), (T[3] + 1.9, "boom")]
       + CTA_SFX(T[4], 3))
