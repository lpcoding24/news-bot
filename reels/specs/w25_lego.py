from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-25-lego.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "LEGO started with wooden [ducks.]", tease="Before the bricks...", tag="BEFORE THEY WERE FAMOUS", size=130)


def s2(ctx, t, d):
    year(ctx, t, 1932, "DENMARK", "A carpenter starts making wooden [toys.]")


def s3(ctx, t, d):
    words_in(ctx, W_("The name comes from two Danish [words...]"), LEFT, 480, 100, t, 0.0, stagger=0.06)
    wooden_duck(ctx, CX, 870 + drop_in(t, 0.2, 700), 0.8, 0.08 * math.sin(t * 5))
    a = ease_out(prog(t, 1.0, 0.3))
    label(ctx, "\"LEG GODT\"", CX, 1230, 120, INK, a, HEAD, True, center=True)
    b = ease_out(prog(t, 1.6, 0.3))
    label(ctx, "= PLAY WELL", CX, 1390, 110, LIME, b, HEAD, True, center=True)


def s4(ctx, t, d):
    words_in(ctx, W_("The plastic bricks came [later.]"), LEFT, 480, 104, t, 0.0, stagger=0.06)
    cols = [RED, YELLOW, BLUE, GREEN, RED, BLUE, YELLOW]
    for i, c in enumerate(cols):
        st = 0.4 + i * 0.22
        if t < st:
            continue
        row, k = divmod(i, 3) if i < 6 else (2, 1)
        x = CX - 260 + k * 260 + (130 if row == 1 else 0)
        y = 1430 - row * 130
        brick(ctx, x, y + drop_in(t, st, 600, 0.35), 1.0, c)


def s5(ctx, t, d):
    cta(ctx, t, "Best LEGO set you ever [had?]", ["Star Wars", "Technic", "A random bucket"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[2] + 1.62, 0.8)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.2, "squish"), (T[2] + 1.0, "pop"), (T[2] + 1.6, "boom")]
       + [(T[3] + 0.4 + i * 0.22 + 0.3, "tick") for i in range(7)] + [(T[3] + 2.0, "ding")]
       + CTA_SFX(T[4], 3))
