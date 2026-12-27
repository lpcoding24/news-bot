from art2 import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-27-dyson.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "[5,127] tries for one vacuum.", tease="Most people quit at 3...", tag="NEVER QUIT", size=132)


def s2(ctx, t, d):
    words_in(ctx, W_("James Dyson hated his vacuum losing [suction.]"), LEFT, 480, 100, t, 0.0, stagger=0.06)
    vacuum(ctx, CX, 1450 + drop_in(t, 0.4, 900), 1.05, 0.05 * math.sin(t * 6), 0)
    stamp(ctx, t, 1.6, "CLOGGED", CX + 180, 1150, col=RED, size=90, rot=0.15)


def s3(ctx, t, d):
    words_in(ctx, W_("So he built prototype after [prototype...]"), LEFT, 480, 100, t, 0.0, stagger=0.06)
    counter(ctx, t, 0.4, 1.8, 1, 5127, lambda v: f"#{v:,.0f}", CX, 1080, 230, LIME, center=True)
    if t > 2.2:
        label(ctx, "over five years", CX, 1230, 50, INK, ease_out(prog(t, 2.2, 0.3)), BODY, True, center=True)


def s4(ctx, t, d):
    words_in(ctx, W_("The result: the first bagless [cyclone] vacuum."), LEFT, 460, 96, t, 0.0, stagger=0.06)
    p = pop(t, 0.6, 0.4)
    vacuum(ctx, CX, 1480, 1.05 * p, 0, t * 9)
    for i in range(5):
        sparkle(ctx, CX - 300 + i * 150, 1000 + (i % 2) * 120, 30, t, 1.2 + i * 0.1)


def s5(ctx, t, d):
    cta(ctx, t, "How many tries would *you* [give] it?", ["3", "100", "5,128"], q_size=118)


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.8, 0.9), (T[1] + 1.62, 0.9), (T[2] + 2.22, 1.0)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")]
       + [(T[1] + 0.8, "boom"), (T[1] + 1.6, "buzz")]
       + [(T[2] + 0.4, "riser")] + [(T[2] + 0.4 + i * 0.09, "tick") for i in range(20)] + [(T[2] + 2.2, "boom")]
       + [(T[3] + 0.6, "pop"), (T[3] + 1.2, "ding")]
       + CTA_SFX(T[4], 3))
