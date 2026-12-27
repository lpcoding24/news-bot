from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-16-henry-ford.mp4"
SLOW = 1.0
D = [1.8, 3.2, 2.9, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Henry Ford failed [twice] first.", tease="Before Ford Motor Company...", tag="LATE BLOOMER", size=134)


def s2(ctx, t, d):
    words_in(ctx, W_("Car company [#1]..."), LEFT, 500, 120, t, 0.0, stagger=0.08)
    x = -400 + ease_out(prog(t, 0.2, 0.8)) * (CX + 400)
    old_car(ctx, x, 1150, 1.0, (0.2, 0.2, 0.22), t * 6 * (1 - prog(t, 0.2, 0.8)))
    stamp(ctx, t, 1.1, "CLOSED 1901", CX, 950, size=96)
    if t > 1.7:
        words_in(ctx, W_("Car company [#2]... later renamed *Cadillac.*"), LEFT, 1340, 76, t, 1.7, stagger=0.05)


def s3(ctx, t, d):
    words_in(ctx, W_("Third try, aged..."), LEFT, 500, 120, t, 0.0, stagger=0.08)
    counter(ctx, t, 0.3, 0.9, 18, 39, lambda v: f"{v:.0f}", CX, 1150, 380, LIME, center=True)
    if t > 1.3:
        label(ctx, "YEARS OLD", CX, 1290, 56, INK, ease_out(prog(t, 1.3, 0.3)), HEAD, True, center=True)


def s4(ctx, t, d):
    pill(ctx, "1903", LEFT, 430, size=40, scale=pop(t, 0.0))
    words_in(ctx, W_("He founds Ford Motor [Company.]"), LEFT, 640, 104, t, 0.1, stagger=0.07)
    road(ctx, 1260, t, 800)
    for k in range(4):
        x = ((t - 0.5) * 520 + k * 330) % (W + 500) - 250
        if t > 0.5 + k * 0.15:
            old_car(ctx, x, 1250, 0.55, (0.15, 0.15, 0.17), t * 10)
    if t > 1.6:
        pill(ctx, "THIRD TIME LUCKY", LEFT, 1420, size=42, scale=pop(t, 1.6))


def s5(ctx, t, d):
    cta(ctx, t, "How many tries would *you* [give] it?", ["One", "Three", "Ten", "As many as it takes"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 1.12, 1.0), (T[2] + 1.22, 1.0), (T[3] + 1.6, 0.5)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.2, "whoosh"), (T[1] + 1.1, "boom"), (T[1] + 1.7, "pop")]
       + [(T[2] + 0.3 + i * 0.06, "tick") for i in range(15)] + [(T[2] + 1.2, "boom")]
       + [(T[3], "pop"), (T[3] + 0.5, "whoosh"), (T[3] + 1.6, "ding")]
       + CTA_SFX(T[4], 4))
