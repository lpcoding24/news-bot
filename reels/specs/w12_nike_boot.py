from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-12-nike-car-boot.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.1, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Nike started in a car [boot.]", tease="Here's the story...", tag="BEFORE THEY WERE FAMOUS", size=134)


def s2(ctx, t, d):
    pill(ctx, "1964", LEFT, 430, size=40, scale=pop(t, 0.0))
    words_in(ctx, W_("A runner and his old coach put in [$500] each."), LEFT, 640, 96, t, 0.1, stagger=0.06)
    for k, x in enumerate((330, 750)):
        person(ctx, x, 1250, 2.6 * pop(t, 0.6 + k * 0.2), INK)
        if t > 1.1 + k * 0.2:
            coin(ctx, x, 1000 + drop_in(t, 1.1 + k * 0.2, 400), 70, "$", YELLOW)
    if t > 1.8:
        label(ctx, "to import Japanese running shoes", CX, 1450, 46, LIME, ease_out(prog(t, 1.8, 0.3)), BODY, True, center=True)


def s3(ctx, t, d):
    words_in(ctx, W_("He sold them from his car at [track] [meets.]"), LEFT, 480, 96, t, 0.0, stagger=0.06)
    # running track lanes
    for k in range(4):
        ctx.new_path()
        ctx.rectangle(0, 1330 + k * 40, W, 6)
        fill(ctx, (0.85, 0.35, 0.25), 0.6)
    x = -500 + ease_out(prog(t, 0.2, 0.8)) * (CX + 120 + 500)
    boot = ease_out(prog(t, 1.0, 0.4))
    hatchback(ctx, x, 1300, 0.95, (0.85, 0.85, 0.88), t * 6 * (1 - prog(t, 0.2, 0.8)), boot)
    for k in range(4):
        p = prog(t, 1.3 + k * 0.15, 0.5)
        if p <= 0:
            continue
        sx = x - 260 - 80 * p * (k + 1)
        sy = 1050 - 260 * math.sin(p * math.pi * 0.9) + k * 20
        trainer(ctx, sx, sy, 0.45, INK if k % 2 else (0.3, 0.55, 0.85), LIME, p * 2)


def s4(ctx, t, d):
    land = back_out(prog(t, 0.0, 0.35))
    label(ctx, "1972", LEFT - 10, 760, 260 if land > 0.01 else 1, LIME, clamp(t * 6), HEAD, True)
    words_in(ctx, W_("They launch their own brand: [Nike.]"), LEFT, 950, 100, t, 0.4, stagger=0.07)
    trainer(ctx, CX, 1330, 1.4 * pop(t, 1.0, 0.45), INK, LIME, -0.08)
    sparkle(ctx, CX - 260, 1250, 140, t, 1.3)
    sparkle(ctx, CX + 280, 1200, 140, t, 1.4)


def s5(ctx, t, d):
    cta(ctx, t, "Your first pair of [Nikes?]", ["Air Max", "Air Force 1", "Jordans", "Never had any"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[2] + 1.0, 0.6), (T[3] + 0.05, 1.0), (T[3] + 1.05, 0.6)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1], "pop"), (T[1] + 0.6, "pop"), (T[1] + 0.8, "pop"), (T[1] + 1.1, "ding"), (T[1] + 1.3, "ding")]
       + [(T[2] + 0.2, "whoosh"), (T[2] + 1.0, "boom")] + [(T[2] + 1.3 + k * 0.15, "pop") for k in range(4)]
       + [(T[3], "boom"), (T[3] + 1.0, "pop"), (T[3] + 1.3, "ding")]
       + CTA_SFX(T[4], 4))
