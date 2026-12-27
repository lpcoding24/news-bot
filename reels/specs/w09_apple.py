from art import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-09-apple-van.mp4"
SLOW = 1.0
D = [1.8, 2.7, 3.3, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Apple was funded by selling a [van.]", tease="And a calculator...", tag="BEFORE THEY WERE FAMOUS", size=124)


def s2(ctx, t, d):
    year(ctx, t, 1976, "CALIFORNIA", "Two friends need cash to build their first [computer.]")


def s3(ctx, t, d):
    words_in(ctx, W_("Jobs sold his [van.]"), LEFT, 460, 96, t, 0.0, stagger=0.08)
    x = -500 + ease_out(prog(t, 0.2, 0.8)) * (380 + 500)
    van(ctx, x, 1020, 0.62, (0.30, 0.55, 0.85), t * 6)
    stamp(ctx, t, 1.0, "SOLD", 380, 880, size=90)
    words_in(ctx, W_("Wozniak sold his [calculator.]"), LEFT, 1250, 84, t, 1.3, stagger=0.07)
    calculator(ctx, 860, 950 + drop_in(t, 1.5, 700), 0.9, 0.1)
    stamp(ctx, t, 2.2, "SOLD", 860, 940, size=90)


def s4(ctx, t, d):
    words_in(ctx, W_("A local shop ordered [50] computers."), LEFT, 480, 100, t, 0.0, stagger=0.07)
    circuit_board(ctx, CX, 1020, 0.9 * pop(t, 0.3, 0.45))
    counter(ctx, t, 0.6, 0.9, 0, 50, lambda v: f"x{v:.0f}", CX, 1400, 140, LIME, center=True)
    if t > 1.8:
        words_in(ctx, W_("Apple was *born.*"), LEFT, 1530 - 30, 70, t, 1.8, stagger=0.06, family=BODY, style="rise")


def s5(ctx, t, d):
    cta(ctx, t, "What would *you* sell to [start?]", ["My car", "My console", "My watch", "Nothing"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[2] + 1.02, 0.8), (T[2] + 2.22, 0.8), (T[3] + 1.52, 0.8)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.2, "whoosh"), (T[2] + 1.0, "boom"), (T[2] + 1.5, "pop"), (T[2] + 2.2, "boom")]
       + [(T[3] + 0.3, "pop")] + [(T[3] + 0.6 + i * 0.06, "tick") for i in range(15)] + [(T[3] + 1.5, "boom"), (T[3] + 1.8, "ding")]
       + CTA_SFX(T[4], 4))
