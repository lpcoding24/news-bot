"""Extra generic illustrations for the 24-31 batch. No logos or real product designs."""
from art import *
from art import _push

GREEN = (0.30, 0.62, 0.35)
ORANGE = (0.95, 0.55, 0.15)
WOOD = (0.80, 0.60, 0.38)
GREY = (0.55, 0.55, 0.60)


def tractor(ctx, x, y, s=1.0, col=ORANGE, roll=0.0):
    _push(ctx, x, y, s)
    rounded(ctx, -170, -150, 230, 110, 16)          # body
    fill(ctx, col)
    rounded(ctx, -30, -270, 150, 140, 14)           # cab frame
    stroke(ctx, DARK, 16)
    rounded(ctx, -14, -254, 118, 100, 10)
    fill(ctx, (0.55, 0.75, 0.9), 0.5)
    rounded(ctx, -150, -220, 26, 80, 6)             # exhaust
    fill(ctx, DARK)
    ctx.restore()
    wheel(ctx, x + 70 * s, y - 40 * s, 95 * s, roll)
    wheel(ctx, x - 140 * s, y - 10 * s, 55 * s, roll * 1.7)


def sports_car(ctx, x, y, s=1.0, col=YELLOW, roll=0.0):
    _push(ctx, x, y, s)
    ctx.move_to(-300, -20)
    ctx.line_to(-280, -80)
    ctx.line_to(-60, -150)
    ctx.line_to(80, -150)
    ctx.line_to(290, -70)
    ctx.line_to(300, -20)
    ctx.close_path()
    fill(ctx, col)
    ctx.move_to(-40, -138)
    ctx.line_to(70, -138)
    ctx.line_to(170, -92)
    ctx.line_to(-150, -92)
    ctx.close_path()
    fill(ctx, DARK, 0.85)
    ctx.restore()
    wheel(ctx, x - 180 * s, y - 15 * s, 55 * s, roll)
    wheel(ctx, x + 180 * s, y - 15 * s, 55 * s, roll)


def wooden_duck(ctx, x, y, s=1.0, rot=0.0):
    _push(ctx, x, y, s, rot)
    ctx.save()
    ctx.scale(1.0, 0.62)
    ctx.arc(0, 0, 150, 0, 2 * math.pi)
    ctx.restore()
    fill(ctx, WOOD)
    ctx.arc(110, -120, 70, 0, 2 * math.pi)
    fill(ctx, WOOD)
    ctx.move_to(170, -130)
    ctx.line_to(250, -110)
    ctx.line_to(172, -95)
    ctx.close_path()
    fill(ctx, ORANGE)
    ctx.arc(125, -140, 10, 0, 2 * math.pi)
    fill(ctx, DARK)
    for wx in (-80, 80):
        ctx.arc(wx, 110, 40, 0, 2 * math.pi)
        fill(ctx, RED)
    ctx.restore()


def brick(ctx, x, y, s=1.0, col=RED, rot=0.0, a=1.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -120, -50, 240, 100, 10)
    fill(ctx, col, a)
    for i in range(4):
        rounded(ctx, -105 + i * 60, -80, 30, 34, 6)
        fill(ctx, col, a)
    rounded(ctx, -120, -50, 240, 100, 10)
    stroke(ctx, BG, 4, 0.25 * a)
    ctx.restore()


def glass(ctx, x, y, s=1.0, fillf=1.0, col=(0.35, 0.18, 0.10)):
    _push(ctx, x, y, s)
    h = 300 * fillf
    ctx.move_to(-95, -300 + (300 - h))
    ctx.line_to(95, -300 + (300 - h))
    ctx.line_to(75, 0)
    ctx.line_to(-75, 0)
    ctx.close_path()
    fill(ctx, col)
    ctx.move_to(-105, -320)
    ctx.line_to(105, -320)
    ctx.line_to(80, 0)
    ctx.line_to(-80, 0)
    ctx.close_path()
    stroke(ctx, INK, 8, 0.8)
    ctx.restore()


def video_window(ctx, x, y, w, h, t, a=1.0, title=""):
    rounded(ctx, x, y, w, h, 24)
    fill(ctx, DARK, a)
    rounded(ctx, x, y, w, h, 24)
    stroke(ctx, INK, 5, 0.3 * a)
    cx, cy = x + w / 2, y + h / 2 - 20
    ctx.move_to(cx - 40, cy - 55)
    ctx.line_to(cx + 60, cy)
    ctx.line_to(cx - 40, cy + 55)
    ctx.close_path()
    fill(ctx, LIME, a)
    rounded(ctx, x + 30, y + h - 50, w - 60, 12, 6)
    fill(ctx, INK, 0.2 * a)
    rounded(ctx, x + 30, y + h - 50, (w - 60) * (0.5 + 0.5 * math.sin(t * 1.5)) * 0.9 + 10, 12, 6)
    fill(ctx, RED, a)
    if title:
        label(ctx, title, x + 30, y + 60, 40, INK, a, BODY, True)


def vacuum(ctx, x, y, s=1.0, rot=0.0, spin=0.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -20, -440, 40, 340, 18)           # handle pole
    fill(ctx, GREY)
    rounded(ctx, -70, -470, 140, 50, 22)           # grip
    fill(ctx, DARK)
    rounded(ctx, -90, -280, 180, 220, 50)          # clear bin
    fill(ctx, (0.75, 0.85, 0.95), 0.35)
    rounded(ctx, -90, -280, 180, 220, 50)
    stroke(ctx, INK, 6, 0.7)
    for k in range(3):                              # cyclone swirl
        r = 60 - k * 18
        ctx.arc(0, -170, r, spin + k, spin + k + 4.2)
        stroke(ctx, LIME, 6, 0.9)
    rounded(ctx, -170, -60, 340, 60, 20)           # floor head
    fill(ctx, YELLOW)
    ctx.restore()


def watch(ctx, x, y, s=1.0, t=0.0, gold=YELLOW):
    _push(ctx, x, y, s)
    rounded(ctx, -60, -280, 120, 560, 30)           # strap
    fill(ctx, gold, 0.85)
    ctx.arc(0, 0, 170, 0, 2 * math.pi)
    fill(ctx, gold)
    ctx.arc(0, 0, 145, 0, 2 * math.pi)
    fill(ctx, DARK)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(120 * math.cos(a), 120 * math.sin(a))
        ctx.line_to(135 * math.cos(a), 135 * math.sin(a))
        stroke(ctx, INK, 6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ln, sp, w in ((70, 0.3, 12), (105, 3.6, 8)):
        a = t * sp - math.pi / 2
        ctx.move_to(0, 0)
        ctx.line_to(ln * math.cos(a), ln * math.sin(a))
        stroke(ctx, INK, w)
    ctx.arc(0, 0, 12, 0, 2 * math.pi)
    fill(ctx, gold)
    ctx.restore()


def bicycle(ctx, x, y, s=1.0, roll=0.0, basket=True):
    wheel(ctx, x - 170 * s, y, 110 * s, roll)
    wheel(ctx, x + 170 * s, y, 110 * s, roll)
    _push(ctx, x, y, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-170, 0)
    ctx.line_to(-40, 0)
    ctx.line_to(110, -170)
    ctx.line_to(-80, -170)
    ctx.line_to(-170, 0)
    ctx.move_to(-40, 0)
    ctx.line_to(-90, -200)
    ctx.move_to(110, -170)
    ctx.line_to(170, 0)
    ctx.move_to(110, -170)
    ctx.line_to(95, -240)
    stroke(ctx, LIME, 16)
    rounded(ctx, -130, -215, 90, 26, 12)           # seat
    fill(ctx, DARK)
    if basket:
        rounded(ctx, 120, -330, 150, 110, 12)
        fill(ctx, WOOD)
        for ex in (150, 200, 245):
            ctx.save()
            ctx.translate(ex, -345)
            ctx.scale(1, 1.3)
            ctx.arc(0, 0, 26, 0, 2 * math.pi)
            ctx.restore()
            fill(ctx, CREAM)
    ctx.restore()


def sausage_roll(ctx, x, y, s=1.0, rot=0.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -190, -70, 380, 140, 60)
    fill(ctx, (0.88, 0.68, 0.38))
    for i in range(6):
        ctx.move_to(-140 + i * 55, -60)
        ctx.line_to(-170 + i * 55, 60)
        stroke(ctx, (0.70, 0.48, 0.22), 8)
    ctx.save()
    ctx.scale(0.6, 1)
    ctx.arc(-315, 0, 55, 0, 2 * math.pi)
    ctx.restore()
    fill(ctx, (0.75, 0.40, 0.32))
    ctx.restore()


def dvd(ctx, x, y, r, rot=0.0, a=1.0):
    _push(ctx, x, y, 1.0, rot)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    fill(ctx, (0.80, 0.82, 0.88), a)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.set_source(_sheen(r))
    ctx.fill()
    ctx.arc(0, 0, r * 0.18, 0, 2 * math.pi)
    fill(ctx, BG, a)
    ctx.restore()


def _sheen(r):
    g = cairo.LinearGradient(-r, -r, r, r)
    g.add_color_stop_rgba(0, 0.6, 0.8, 1.0, 0.35)
    g.add_color_stop_rgba(0.5, 1.0, 0.6, 0.9, 0.15)
    g.add_color_stop_rgba(1, 0.6, 1.0, 0.7, 0.35)
    return g


def envelope(ctx, x, y, w, h, col=RED, rot=0.0, a=1.0):
    _push(ctx, x, y, 1.0, rot)
    rounded(ctx, -w / 2, -h / 2, w, h, 14)
    fill(ctx, col, a)
    ctx.move_to(-w / 2, -h / 2)
    ctx.line_to(0, h * 0.1)
    ctx.line_to(w / 2, -h / 2)
    stroke(ctx, BG, 6, 0.4 * a)
    ctx.restore()


def shop_front(ctx, x, y, w, h, name, col=BLUE, lit=1.0):
    rounded(ctx, x, y, w, h, 10)
    fill(ctx, (0.25, 0.25, 0.28))
    rounded(ctx, x, y, w, 110, 10)
    fill(ctx, col)
    label(ctx, name, x + w / 2, y + 75, 56, INK, 1, HEAD, True, center=True)
    rounded(ctx, x + 40, y + 150, w - 80, h - 190, 8)
    fill(ctx, YELLOW, 0.15 + 0.6 * lit)
