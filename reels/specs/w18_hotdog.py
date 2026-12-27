from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-18-costco-hot-dog.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.2, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "$1.50 since [1985.]", tease="Guess what it buys...", tag="CRAZY NUMBERS", size=150)


def s2(ctx, t, d):
    words_in(ctx, W_("Costco's hot dog and drink [combo.]"), LEFT, 500, 104, t, 0.0, stagger=0.07)
    hotdog(ctx, 420, 1150 + drop_in(t, 0.3, 700), 1.0)
    soda_cup(ctx, 820, 1150 + drop_in(t, 0.5, 700), 1.0)
    stamp(ctx, t, 1.4, "$1.50", CX, 1400, size=150, rot=-0.12)


def s3(ctx, t, d):
    words_in(ctx, W_("The years kept [going...]"), LEFT, 500, 104, t, 0.0, stagger=0.07)
    counter(ctx, t, 0.3, 1.6, 1985, 2026, lambda v: f"{v:.0f}", CX, 950, 230, INK, center=True)
    label(ctx, "THE PRICE:", CX, 1170, 50, MUTED, ease_out(prog(t, 0.5, 0.3)), HEAD, True, center=True)
    if t > 0.5:
        wob = 0.04 * math.sin(t * 9) if t < 1.9 else 0
        ctx.save()
        ctx.translate(CX, 1310)
        ctx.rotate(wob)
        label(ctx, "$1.50", 0, 60, 200, LIME, 1, HEAD, True, center=True)
        ctx.restore()
    stamp(ctx, t, 2.0, "SAME", CX + 280, 1460, size=80, rot=0.15)


def s4(ctx, t, d):
    words_in(ctx, W_("Its boss says it won't change while he's [around.]"), LEFT, 480, 96, t, 0.0, stagger=0.06)
    p = pop(t, 0.8, 0.35)
    if p > 0.01:
        ctx.save()
        ctx.translate(CX, 1150)
        ctx.scale(p, p)
        chat_bubble(ctx, -420, -110, 840, 220, "", LIME, BG, True)
        label(ctx, "\"$1.50, for this", -370, -20, 64, BG, 1, HEAD, True)
        label(ctx, "hot dog?\"", -370, 60, 64, BG, 1, HEAD, True)
        ctx.restore()
    if t > 1.6:
        label(ctx, "Over 245 million combos sold in 2025", CX, 1450, 44, INK, ease_out(prog(t, 1.6, 0.3)), BODY, True, center=True)


def s5(ctx, t, d):
    cta(ctx, t, "Would *you* pay [more?]", ["Yes", "No way", "$2 max"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 1.42, 1.0), (T[2] + 2.02, 0.9), (T[3] + 0.8, 0.5)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.3, "boom"), (T[1] + 0.5, "boom"), (T[1] + 1.4, "boom")]
       + [(T[2] + 0.3 + i * 0.08, "tick") for i in range(20)] + [(T[2] + 2.0, "boom")]
       + [(T[3] + 0.8, "pop"), (T[3] + 1.6, "ding")]
       + CTA_SFX(T[4], 3))
