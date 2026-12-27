from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-21-google.mp4"
SLOW = 1.0
D = [1.8, 3.0, 3.1, 2.9, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Google is a [typo.]", tease="Here's the real word...", tag="CRAZY NUMBERS", size=150)


def s2(ctx, t, d):
    words_in(ctx, W_("The founders wanted [googol]..."), LEFT, 500, 104, t, 0.0, stagger=0.07)
    search_bar(ctx, LEFT, 840, W - 2 * LEFT, "googol", prog(t, 0.4, 0.6), True, t)
    words_in(ctx, W_("= the number 1 followed by [100] zeros."), LEFT, 1110, 76, t, 1.1, stagger=0.05)


def s3(ctx, t, d):
    # the hundred zeros tumble down the screen
    words_in(ctx, W_("That's this many:"), LEFT, 480, 96, t, 0.0, stagger=0.07)
    font(ctx, HEAD, 64)
    n = int(clamp(prog(t, 0.3, 1.6)) * 101)
    for i in range(n):
        r, c = divmod(i, 13)
        ch = "1" if i == 0 else "0"
        ctx.set_source_rgba(*(LIME if i == 0 else INK), 1)
        ctx.move_to(LEFT + c * 68, 640 + r * 96)
        ctx.show_text(ch)


def s4(ctx, t, d):
    words_in(ctx, W_("A huge number for all the [information] they wanted to organise."), LEFT, 460, 84, t, 0.0, stagger=0.05)
    for i in range(16):
        r, c = divmod(i, 4)
        p = pop(t, 0.6 + i * 0.05, 0.3)
        if p <= 0.01:
            continue
        x, y = LEFT + 40 + c * 230, 900 + r * 140
        rounded(ctx, x, y, 190 * p, 110 * p, 12)
        fill(ctx, CREAM, 0.9)
        for k in range(3):
            ctx.new_path()
            ctx.rectangle(x + 20, y + 22 + k * 26, (150 - k * 30) * p, 10)
            fill(ctx, MUTED)


def s5(ctx, t, d):
    cta(ctx, t, "Did you [know] this?", ["Yes", "No idea", "Mind blown"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.9)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.4 + i * 0.1, "tick") for i in range(6)] + [(T[1] + 1.1, "pop")]
       + [(T[2] + 0.3 + i * 0.08, "tick") for i in range(20)] + [(T[2] + 1.9, "ding")]
       + [(T[3] + 0.6 + i * 0.1, "pop") for i in range(8)]
       + CTA_SFX(T[4], 3))
