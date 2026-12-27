from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-30-rolex.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Rolex was founded in [London.]", tease="Not Switzerland...", tag="BEFORE THEY WERE FAMOUS", size=134)


def s2(ctx, t, d):
    year(ctx, t, 1905, "LONDON", "Hans Wilsdorf and Alfred Davis start a watch [company.]")


def s3(ctx, t, d):
    words_in(ctx, W_("In 1908 he registers the name [Rolex.]"), LEFT, 460, 100, t, 0.0, stagger=0.06)
    p = pop(t, 0.5, 0.45)
    if p > 0.01:
        watch(ctx, CX, 1150, 1.25 * p, t * 2)
    for i in range(4):
        sparkle(ctx, CX - 330 + i * 220, 860 + (i % 2) * 500, 30, t, 1.0 + i * 0.12)


def s4(ctx, t, d):
    words_in(ctx, W_("In 1919, high UK taxes pushed it to [Geneva.]"), LEFT, 460, 96, t, 0.0, stagger=0.06)
    a = ease_out(prog(t, 0.6, 0.3))
    ctx.arc(LEFT + 80, 1150, 26, 0, 2 * math.pi)
    fill(ctx, INK, a)
    label(ctx, "LONDON", LEFT + 20, 1250, 60, INK, a, HEAD, True)
    arrow(ctx, LEFT + 130, 1150, W - LEFT - 150, 1150, ease_in_out(prog(t, 0.9, 0.8)))
    b = pop(t, 1.7, 0.35)
    if b > 0.01:
        ctx.arc(W - LEFT - 80, 1150, 32 * b, 0, 2 * math.pi)
        fill(ctx, LIME)
        label(ctx, "GENEVA", W - LEFT - 300, 1250, 60, LIME, min(1, b), HEAD, True)


def s5(ctx, t, d):
    cta(ctx, t, "Would *you* buy a [Rolex?]", ["Already have", "One day", "Casio for life"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[2] + 0.52, 0.8), (T[3] + 1.72, 0.8)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.5, "boom"), (T[2] + 1.0, "ding")]
       + [(T[3] + 0.6, "pop"), (T[3] + 0.9, "whoosh"), (T[3] + 1.7, "boom")]
       + CTA_SFX(T[4], 3))
