from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-29-netflix.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.1, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Netflix was for sale for [$50m.]", tease="Guess who said no...", tag="CRAZY NUMBERS", size=132)


def s2(ctx, t, d):
    year(ctx, t, 2000, "DALLAS", "Netflix offers to sell itself to [Blockbuster.]")


def s3(ctx, t, d):
    words_in(ctx, W_("Back then it mailed [DVDs] and was losing money."), LEFT, 460, 96, t, 0.0, stagger=0.06)
    for i in range(3):
        st = 0.5 + i * 0.25
        if t < st:
            continue
        x = CX - 300 + i * 300
        envelope(ctx, x, 1130 + drop_in(t, st, 700), 240, 160, RED, (i - 1) * 0.12)
        dvd(ctx, x, 1060 + drop_in(t, st, 700), 70, t)
    stamp(ctx, t, 1.9, "-$57m", CX, 1400, col=RED, size=100, rot=0.1)


def s4(ctx, t, d):
    words_in(ctx, W_("Blockbuster said [no.]"), LEFT, 460, 120, t, 0.0, stagger=0.07)
    stamp(ctx, t, 0.5, "NO DEAL", CX, 860, col=RED, size=140, rot=-0.15)
    if t > 1.2:
        a = ease_out(prog(t, 1.2, 0.3))
        label(ctx, "Today Netflix is worth billions.", LEFT, 1130, 60, INK, a, HEAD, True)
    if t > 1.9:
        a = ease_out(prog(t, 1.9, 0.3))
        label(ctx, "There's one Blockbuster left.", LEFT, 1240, 60, LIME, a, HEAD, True)
        shop_front(ctx, CX - 220, 1290, 440, 250, "VIDEO", BLUE, 0.6 + 0.3 * math.sin(t * 6))


def s5(ctx, t, d):
    cta(ctx, t, "Would *you* have bought [it?]", ["Instantly", "No way", "For $5m"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[2] + 1.92, 0.8), (T[3] + 0.52, 1.1)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.5 + i * 0.25, "pop") for i in range(3)] + [(T[2] + 1.9, "buzz")]
       + [(T[3] + 0.5, "boom"), (T[3] + 1.2, "pop"), (T[3] + 1.9, "ding")]
       + CTA_SFX(T[4], 3))
