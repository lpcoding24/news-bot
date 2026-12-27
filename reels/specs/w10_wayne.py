from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-10-ronald-wayne.mp4"
SLOW = 1.0
D = [1.8, 2.8, 2.9, 3.1, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "He sold 10% of Apple for [$800.]", tease="After just 12 days...", tag="CRAZY NUMBERS", size=130)


def s2(ctx, t, d):
    pill(ctx, "1976", LEFT, 430, size=40, scale=pop(t, 0.0))
    words_in(ctx, W_("Apple had *three* founders, not two."), LEFT, 640, 100, t, 0.1, stagger=0.07)
    for k in range(3):
        col = LIME if k == 2 else INK
        person(ctx, 280 + k * 260, 1200, 2.6 * pop(t, 0.6 + k * 0.2), col)
    if t > 1.4:
        label(ctx, "Ronald Wayne", 800, 1390, 52, LIME, ease_out(prog(t, 1.4, 0.3)), HEAD, True, center=True)


def s3(ctx, t, d):
    words_in(ctx, W_("He left after [12] days."), LEFT, 520, 110, t, 0.0, stagger=0.08)
    day = int(clamp(prog(t, 0.4, 1.0)) * 11) + 1
    rounded(ctx, CX - 220, 800, 440, 460, 30)
    fill(ctx, CREAM, ease_out(prog(t, 0.2, 0.3)))
    rounded(ctx, CX - 220, 800, 440, 110, 30)
    fill(ctx, RED, ease_out(prog(t, 0.2, 0.3)))
    if t > 0.3:
        label(ctx, "DAY", CX, 880, 56, CREAM, 1, HEAD, True, center=True)
        label(ctx, str(day), CX, 1180, 230, DARK, 1, HEAD, True, center=True)
    stamp(ctx, t, 1.6, "I QUIT", CX, 1340, size=100)


def s4(ctx, t, d):
    words_in(ctx, W_("He sold his 10% stake for [$800.]"), LEFT, 480, 100, t, 0.0, stagger=0.07)
    cx, cy, r = CX, 1080, 250
    a = pop(t, 0.3, 0.4)
    if a > 0.01:
        ctx.new_path()
        ctx.arc(cx, cy, r * a, 0, 2 * math.pi)
        fill(ctx, INK, 0.18)
        # the 10% slice flies out of the pie
        f = ease_out(prog(t, 1.0, 0.6))
        ang0, ang1 = -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.1
        mid = (ang0 + ang1) / 2
        ox, oy = math.cos(mid) * 160 * f, math.sin(mid) * 160 * f
        ctx.move_to(cx + ox, cy + oy)
        ctx.arc(cx + ox, cy + oy, r * a, ang0, ang1)
        ctx.close_path()
        fill(ctx, LIME)
    if t > 1.5:
        pill(ctx, "= $800", CX + 80, 760, size=56, scale=pop(t, 1.5))


def s5(ctx, t, d):
    cta(ctx, t, "Would *you* have [stayed?]", ["Stayed", "Left too", "Took the $800"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[2] + 1.62, 1.0), (T[3] + 1.52, 0.9)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1], "pop"), (T[1] + 0.6, "pop"), (T[1] + 0.8, "pop"), (T[1] + 1.0, "pop"), (T[1] + 1.4, "ding")]
       + [(T[2] + 0.4 + i * 0.09, "tick") for i in range(12)] + [(T[2] + 1.6, "boom")]
       + [(T[3] + 0.3, "pop"), (T[3] + 1.0, "whoosh"), (T[3] + 1.5, "boom")]
       + CTA_SFX(T[4], 3))
