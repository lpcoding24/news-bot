from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-26-coca-cola.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Coca-Cola sold [9] drinks a day.", tease="In its first year...", tag="CRAZY NUMBERS", size=132)


def s2(ctx, t, d):
    year(ctx, t, 1886, "ATLANTA", "A pharmacist sells it for [5 cents] a glass.")


def s3(ctx, t, d):
    words_in(ctx, W_("Year one: about [9] a day."), LEFT, 480, 110, t, 0.0, stagger=0.07)
    for i in range(9):
        st = 0.4 + i * 0.15
        p = pop(t, st, 0.3)
        if p <= 0.01:
            continue
        r, c = divmod(i, 3)
        glass(ctx, CX - 280 + c * 280, 920 + r * 230 + 200, 0.62 * p, 1.0)


def s4(ctx, t, d):
    words_in(ctx, W_("Today the company serves about..."), LEFT, 480, 100, t, 0.0, stagger=0.06)
    for i in range(5):
        sparkle(ctx, CX - 360 + i * 180, 900 + (i % 2) * 330, 30, t, 1.7 + i * 0.08)
    counter(ctx, t, 0.5, 1.2, 0, 2.2, lambda v: f"{v:.1f} billion", CX, 1080, 170, LIME, center=True)
    if t > 1.9:
        label(ctx, "drinks a day, across all its brands", CX, 1220, 44, INK, ease_out(prog(t, 1.9, 0.3)), center=True)


def s5(ctx, t, d):
    cta(ctx, t, "Full fat or [Zero?]", ["Full fat", "Zero", "Neither"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[3] + 1.72, 1.1)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.4 + i * 0.15, "pop") for i in range(9)]
       + [(T[3] + 0.5, "riser")] + [(T[3] + 0.5 + i * 0.08, "tick") for i in range(15)] + [(T[3] + 1.7, "boom"), (T[3] + 1.9, "ding")]
       + CTA_SFX(T[4], 3))
