from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-07-mcdonalds-property.mp4"
SLOW = 1.0
D = [1.8, 2.6, 3.0, 3.2, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "McDonald's real money? [Property.]", tease="Not burgers...", tag="HOW IT MAKES MONEY", size=124)


def s2(ctx, t, d):
    words_in(ctx, W_("Burgers bring the [customers...]"), LEFT, 520, 110, t, 0.0, stagger=0.08)
    burger(ctx, CX, 1050, 1.3 * pop(t, 0.3, 0.45))
    for k in range(6):
        p = ease_out(prog(t, 0.6 + k * 0.12, 0.9))
        side = -1 if k % 2 else 1
        x = CX + side * (600 - (420 - (k // 2) * 130) * p)
        person(ctx, x, 1400, 1.3, INK, clamp(p * 3))


def s3(ctx, t, d):
    words_in(ctx, W_("...but it often owns the [land] under them."), LEFT, 480, 100, t, 0.0, stagger=0.07)
    gy = 1300
    a = ease_out(prog(t, 0.3, 0.4))
    # ground slab lights up lime with a LAND tag
    ctx.rectangle(LEFT, gy, W - 2 * LEFT, 140)
    fill(ctx, LIME if t > 1.2 else (0.35, 0.3, 0.25), a)
    building(ctx, CX, gy + drop_in(t, 0.5, 500), 420, 360, (0.75, 0.2, 0.2))
    if t > 1.2:
        label(ctx, "THE LAND", CX, gy + 95, 64, BG, ease_out(prog(t, 1.2, 0.2)), HEAD, True, center=True)
        sparkle(ctx, LEFT + 60, gy, 120, t, 1.2)
        sparkle(ctx, W - LEFT - 60, gy, 120, t, 1.3)


def s4(ctx, t, d):
    words_in(ctx, W_("Owners pay it [rent] plus a cut of sales."), LEFT, 480, 100, t, 0.0, stagger=0.07)
    building(ctx, 260, 1300, 260, 300, (0.75, 0.2, 0.2))
    label(ctx, "RESTAURANT", 260, 1360, 36, INK, 0.8, BODY, True, center=True)
    building(ctx, 820, 1300, 280, 420, (0.3, 0.3, 0.35))
    label(ctx, "McDONALD'S", 820, 1360, 36, LIME, 0.9, BODY, True, center=True)
    for k in range(5):
        e = (t - 0.6 - k * 0.3)
        if e < 0:
            continue
        f = (e % 1.2) / 1.2
        x = 300 + (780 - 300) * f
        y = 1000 - 140 * math.sin(f * math.pi)
        banknote(ctx, x, y, 150, 0.3 * math.sin(e * 3), 1 - f * 0.3)
    if t > 1.9:
        pill(ctx, "PROPERTY = PROFIT", LEFT, 1420, size=40, scale=pop(t, 1.9))


def s5(ctx, t, d):
    cta(ctx, t, "Did you [know] this?", ["Yes", "No idea", "Mind blown"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[2] + 0.9, 0.9), (T[3] + 1.9, 0.5)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.3, "pop")] + [(T[1] + 0.6 + k * 0.12, "tick") for k in range(6)]
       + [(T[2] + 0.5, "whoosh"), (T[2] + 0.9, "boom"), (T[2] + 1.2, "ding")]
       + [(T[3] + 0.6 + k * 0.3, "pop") for k in range(5)] + [(T[3] + 1.9, "boom")]
       + CTA_SFX(T[4], 3))
