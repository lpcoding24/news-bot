from art import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-22-walt-disney.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Disney's first studio went [bankrupt.]", tease="Here's what he did...", tag="LATE BLOOMER", size=124)


def s2(ctx, t, d):
    year(ctx, t, 1923, "KANSAS CITY", "A distributor fails to pay. The studio [collapses.]")
    stamp(ctx, t, 2.0, "BANKRUPT", CX, 1450, size=96)


def s3(ctx, t, d):
    words_in(ctx, W_("So he sold his [camera]..."), LEFT, 500, 110, t, 0.0, stagger=0.08)
    film_camera(ctx, CX, 1150 + drop_in(t, 0.3, 700), 1.4, t)
    stamp(ctx, t, 1.4, "SOLD", CX, 1000, size=130)


def s4(ctx, t, d):
    words_in(ctx, W_("...moved to Hollywood and started [again] with his brother Roy."), LEFT, 460, 84, t, 0.0, stagger=0.05)
    road(ctx, 1300, t, 700)
    x = -400 + ease_out(prog(t, 0.3, 1.0)) * (W - 300 + 400)
    old_car(ctx, x, 1300, 0.6, (0.2, 0.2, 0.22), t * 8)
    for k in range(3):
        building(ctx, 700 + k * 170, 1200, 150, 220 + k * 60, (0.3, 0.3, 0.35))
    if t > 1.5:
        pill(ctx, "HOLLYWOOD", 640, 820, size=44, scale=pop(t, 1.5))
    sparkle(ctx, 860, 1000, 220, t, 1.6)


def s5(ctx, t, d):
    cta(ctx, t, "Favourite Disney [film?]", ["The Lion King", "Frozen", "Toy Story", "Aladdin"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[1] + 2.02, 1.0), (T[2] + 1.42, 1.0)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")] + YEAR_SFX(T[1]) + [(T[1] + 2.0, "boom")]
       + [(T[2] + 0.3, "pop"), (T[2] + 1.4, "boom")]
       + [(T[3] + 0.3, "whoosh"), (T[3] + 1.5, "pop"), (T[3] + 1.6, "ding")]
       + CTA_SFX(T[4], 4))
