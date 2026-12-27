from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-19-spotify.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.1, 3.1, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Spotify gives most of its money [away.]", tease="Here's where it goes...", tag="HOW IT MAKES MONEY", size=124)


def s2(ctx, t, d):
    words_in(ctx, W_("You pay for [Premium]..."), LEFT, 500, 110, t, 0.0, stagger=0.08)
    a = pop(t, 0.3, 0.4)
    if a > 0.01:
        ctx.save()
        ctx.translate(CX, 1130)
        ctx.scale(a, a)
        phone_slab(ctx, 0, 0, 1.1, (0.12, 0.12, 0.14))
        music_bars(ctx, -125, 120, t, 5, 36, 220)
        ctx.restore()
    for k in range(3):
        coin(ctx, CX + (k - 1) * 150, 760 + drop_in(t, 1.0 + k * 0.15, 300) + 450 * ease_in(prog(t, 1.5 + k * 0.1, 0.5)), 50, "£", YELLOW, 1 - prog(t, 1.9 + k * 0.1, 0.2))


def s3(ctx, t, d):
    words_in(ctx, W_("It paid out [$11 billion+] to music rights holders in 2025."), LEFT, 460, 88, t, 0.0, stagger=0.05)
    building(ctx, 260, 1420, 260, 300, (0.3, 0.3, 0.35))
    label(ctx, "LABELS", 260, 1480, 40, INK, 0.9, HEAD, True, center=True)
    building(ctx, 820, 1420, 260, 300, (0.3, 0.3, 0.35))
    label(ctx, "PUBLISHERS", 820, 1480, 40, INK, 0.9, HEAD, True, center=True)
    for k in range(8):
        e = t - 0.6 - k * 0.15
        if e < 0:
            continue
        f = (e % 1.0)
        tx = 260 if k % 2 else 820
        x = CX + (tx - CX) * f
        y = 900 + 300 * f - 120 * math.sin(f * math.pi)
        banknote(ctx, x, y, 140, 0.5 * math.sin(e * 4), 1 - f * 0.4)


def funnel_person(ctx, x, y, s, col):
    person(ctx, x, y, s, col)


def s4(ctx, t, d):
    words_in(ctx, W_("And free users are a [funnel] to Premium."), LEFT, 480, 96, t, 0.0, stagger=0.06)
    ctx.new_path()
    ctx.move_to(CX - 330, 860)
    ctx.line_to(CX + 330, 860)
    ctx.line_to(CX + 70, 1180)
    ctx.line_to(CX + 70, 1300)
    ctx.line_to(CX - 70, 1300)
    ctx.line_to(CX - 70, 1180)
    ctx.close_path()
    fill(ctx, INK, 0.14 * ease_out(prog(t, 0.2, 0.3)))
    label(ctx, "FREE", CX, 930, 44, INK, ease_out(prog(t, 0.3, 0.3)), HEAD, True, center=True)
    for k in range(7):
        e = t - 0.5 - k * 0.2
        if e < 0:
            continue
        f = min(1, e / 0.9)
        x = CX + (k - 3) * 80 * (1 - f)
        y = 840 + 600 * f
        funnel_person(ctx, x, y, 0.8, LIME if f > 0.65 else INK)
    if t > 1.9:
        pill(ctx, "PREMIUM", CX - 120, 1460, size=44, scale=pop(t, 1.9))


def s5(ctx, t, d):
    cta(ctx, t, "Free or [Premium?]", ["Free", "Premium", "Family plan", "Student"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[3] + 1.9, 0.6)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.3, "pop")] + [(T[1] + 1.0 + k * 0.15, "tick") for k in range(3)] + [(T[1] + 1.6, "whoosh")]
       + [(T[2] + 0.6 + k * 0.15, "pop") for k in range(8)]
       + [(T[3] + 0.5 + k * 0.2, "pop") for k in range(7)] + [(T[3] + 1.9, "ding")]
       + CTA_SFX(T[4], 4))
