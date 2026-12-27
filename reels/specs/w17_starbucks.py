from art import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-17-starbucks.mp4"
SLOW = 1.0
D = [1.8, 2.8, 2.9, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Starbucks didn't sell [coffee] drinks.", tease="At first...", tag="BEFORE THEY WERE FAMOUS", size=124)


def s2(ctx, t, d):
    year(ctx, t, 1971, "SEATTLE", "It sold coffee [beans] and brewing kit.")
    for k in range(3):
        coffee_bag(ctx, 270 + k * 270, 1400 + drop_in(t, 1.6 + k * 0.12, 600), 0.6, 0.06 * (k - 1))


def s3(ctx, t, d):
    pill(ctx, "1983", LEFT, 430, size=40, scale=pop(t, 0.0))
    words_in(ctx, W_("Howard Schultz visits espresso bars in [Milan.]"), LEFT, 640, 96, t, 0.1, stagger=0.06)
    for k in range(3):
        coffee_cup(ctx, 270 + k * 270, 1200 + drop_in(t, 0.8 + k * 0.15, 600), 0.9, t + k)
    if t > 1.7:
        label(ctx, "He wants the same in Seattle", CX, 1450, 48, LIME, ease_out(prog(t, 1.7, 0.3)), BODY, True, center=True)


def s4(ctx, t, d):
    pill(ctx, "1987", LEFT, 430, size=40, scale=pop(t, 0.0))
    words_in(ctx, W_("He buys the [company.]"), LEFT, 640, 110, t, 0.1, stagger=0.08)
    stamp(ctx, t, 0.8, "SOLD", CX, 920, size=140)
    for i in range(12):
        r, c = divmod(i, 6)
        p = pop(t, 1.3 + i * 0.05, 0.3)
        if p > 0.01:
            coffee_cup(ctx, LEFT + 75 + c * 150, 1200 + r * 220, 0.5 * p, t + i)


def s5(ctx, t, d):
    cta(ctx, t, "What's your Starbucks [order?]", ["Latte", "Flat white", "Frappuccino", "Just water"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[3] + 0.82, 1.0)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")] + YEAR_SFX(T[1])
       + [(T[1] + 1.6 + k * 0.12, "pop") for k in range(3)]
       + [(T[2], "pop")] + [(T[2] + 0.8 + k * 0.15, "pop") for k in range(3)] + [(T[2] + 1.7, "ding")]
       + [(T[3], "pop"), (T[3] + 0.8, "boom")] + [(T[3] + 1.3 + i * 0.1, "pop") for i in range(8)]
       + CTA_SFX(T[4], 4))
