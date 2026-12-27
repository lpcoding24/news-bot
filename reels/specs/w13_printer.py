from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-13-printer-ink.mp4"
SLOW = 1.0
D = [1.8, 2.9, 3.1, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Printers are often sold at a [loss.]", tease="It's on purpose...", tag="HOW IT MAKES MONEY", size=124)


def s2(ctx, t, d):
    words_in(ctx, W_("The printer is often sold at [cost]..."), LEFT, 500, 100, t, 0.0, stagger=0.07)
    printer(ctx, CX, 1150 + drop_in(t, 0.3, 700), 1.3, prog(t, 1.0, 0.8))
    stamp(ctx, t, 1.7, "CHEAP", CX, 900, size=120)


def s3(ctx, t, d):
    words_in(ctx, W_("...or even at a [loss.]"), LEFT, 500, 110, t, 0.0, stagger=0.08)
    # a falling price line
    ctx.new_path()
    pts = [(LEFT, 900), (CX - 100, 980), (CX + 80, 1150), (W - LEFT, 1380)]
    f = ease_in_out(prog(t, 0.4, 1.0))
    ctx.move_to(*pts[0])
    n = len(pts) - 1
    for i in range(1, n + 1):
        if f * n >= i:
            ctx.line_to(*pts[i])
        else:
            k = f * n - (i - 1)
            x0, y0 = pts[i - 1]
            x1, y1 = pts[i]
            ctx.line_to(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)
            break
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    stroke(ctx, RED, 14)
    label(ctx, "PROFIT ON THE PRINTER", LEFT, 850, 40, MUTED, ease_out(prog(t, 0.3, 0.3)), BODY, True)


def s4(ctx, t, d):
    money_rain(ctx, t, 1.2, 10, 4)
    words_in(ctx, W_("The money is in the [ink.]"), LEFT, 500, 110, t, 0.0, stagger=0.08)
    cols = [(0.1, 0.65, 0.85), (0.85, 0.2, 0.6), YELLOW, DARK]
    for i in range(8):
        r, c = divmod(i, 4)
        ink_cartridge(ctx, LEFT + 110 + c * 230, 900 + r * 300 + drop_in(t, 0.3 + i * 0.1, 700), 0.85, cols[c], 0.05 * math.sin(t * 3 + i))
    if t > 1.8:
        pill(ctx, "RAZOR AND BLADES MODEL", LEFT, 1440, size=38, scale=pop(t, 1.8))


def s5(ctx, t, d):
    cta(ctx, t, "Most annoying [refill?]", ["Ink", "Razor blades", "Coffee pods", "Water filters"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 1.72, 1.0), (T[2] + 1.2, 0.7), (T[3] + 1.8, 0.5)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.3, "boom"), (T[1] + 1.0, "buzz"), (T[1] + 1.7, "boom")]
       + [(T[2] + 0.4, "riser"), (T[2] + 1.2, "boom")]
       + [(T[3] + 0.3 + i * 0.1, "pop") for i in range(8)] + [(T[3] + 1.2, "ding"), (T[3] + 1.8, "boom")]
       + CTA_SFX(T[4], 4))
