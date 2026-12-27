from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-11-ray-kroc.mp4"
SLOW = 1.0
D = [1.8, 2.9, 2.9, 3.1, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def mixer(ctx, x, y, s, t):
    ctx.new_path()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rounded(ctx, -150, 80, 300, 60, 20)
    fill(ctx, (0.75, 0.78, 0.82))
    ctx.rectangle(-30, -260, 60, 340)
    fill(ctx, (0.75, 0.78, 0.82))
    rounded(ctx, -150, -330, 300, 100, 40)
    fill(ctx, (0.6, 0.65, 0.7))
    for k in range(3):
        ctx.move_to(-100 + k * 100, -230)
        ctx.line_to(-100 + k * 100 + 10 * math.sin(t * 40 + k), -100)
        stroke(ctx, INK, 6)
        ctx.move_to(-120 + k * 100, -60)
        ctx.line_to(-80 + k * 100, -60)
        ctx.line_to(-90 + k * 100, 80)
        ctx.line_to(-110 + k * 100, 80)
        ctx.close_path()
        fill(ctx, (0.9, 0.9, 0.92), 0.9)
    ctx.restore()


def s1(ctx, t, d):
    hook(ctx, t, "Ray Kroc joined McDonald's at [52.]", tease="Selling milkshake mixers...", tag="LATE BLOOMER", size=124)


def s2(ctx, t, d):
    words_in(ctx, W_("Ray Kroc sold [milkshake] mixers."), LEFT, 500, 104, t, 0.0, stagger=0.07)
    mixer(ctx, CX - 180, 1250 + drop_in(t, 0.3, 700), 1.0, t)
    counter(ctx, t, 0.9, 0.8, 18, 52, lambda v: f"{v:.0f}", 770, 1150, 260, LIME, center=True)
    if t > 1.7:
        label(ctx, "YEARS OLD", 770, 1240, 50, INK, ease_out(prog(t, 1.7, 0.3)), HEAD, True, center=True)


def s3(ctx, t, d):
    words_in(ctx, W_("At [52], he opened his first McDonald's franchise."), LEFT, 480, 96, t, 0.0, stagger=0.06)
    building(ctx, CX, 1350 + drop_in(t, 0.4, 700), 440, 380, (0.75, 0.2, 0.2))
    pill(ctx, "#1", CX - 70, 860, size=70, scale=pop(t, 1.0))
    sparkle(ctx, CX, 1100, 260, t, 1.0)


def s4(ctx, t, d):
    words_in(ctx, W_("Then he bought out the McDonald [brothers.]"), LEFT, 480, 100, t, 0.0, stagger=0.07)
    for i in range(18):
        r, c = divmod(i, 6)
        p = pop(t, 0.6 + i * 0.05, 0.3)
        if p > 0.01:
            building(ctx, LEFT + 75 + c * 150, 1000 + r * 190, 120 * p, 150 * p, (0.75, 0.2, 0.2))
    if t > 1.8:
        pill(ctx, "A GLOBAL CHAIN", LEFT, 1440, size=42, scale=pop(t, 1.8))


def s5(ctx, t, d):
    cta(ctx, t, "Is it ever too late to [start?]", ["Never", "Sometimes", "Yes"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 1.72, 1.0), (T[2] + 0.85, 0.8), (T[3] + 1.8, 0.6)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.3, "buzz")] + [(T[1] + 0.9 + i * 0.06, "tick") for i in range(13)] + [(T[1] + 1.7, "boom")]
       + [(T[2] + 0.4, "whoosh"), (T[2] + 0.85, "boom"), (T[2] + 1.0, "ding")]
       + [(T[3] + 0.6 + i * 0.1, "pop") for i in range(10)] + [(T[3] + 1.8, "boom")]
       + CTA_SFX(T[4], 3))
