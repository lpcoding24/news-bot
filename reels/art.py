"""Shared illustration kit for Success Behind It Reels. Generic objects only: no logos, mascots or real product designs."""
import math
from reel import *

RED = (0.93, 0.27, 0.27)
YELLOW = (0.98, 0.80, 0.18)
BLUE = (0.25, 0.55, 0.95)
BROWN = (0.62, 0.47, 0.30)
DARK = (0.17, 0.17, 0.19)
CREAM = (0.95, 0.93, 0.87)
CX = W / 2


def _push(ctx, x, y, s=1.0, rot=0.0):
    ctx.new_path()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    if s <= 0.001:
        s = 0.001
    ctx.scale(s, s)


def fill(ctx, col, a=1.0):
    ctx.set_source_rgba(*col, a)
    ctx.fill()


def stroke(ctx, col, w, a=1.0):
    ctx.set_source_rgba(*col, a)
    ctx.set_line_width(w)
    ctx.stroke()


def pop(t, start, dur=0.35):
    """0 → 1 with overshoot, for things popping in."""
    return back_out(prog(t, start, dur))


def drop_in(t, start, dist=700, dur=0.45):
    """Y offset for something falling in from above and bouncing."""
    return -(1 - back_out(prog(t, start, dur))) * dist


def label(ctx, text, x, y, size=46, col=INK, a=1.0, family=BODY, bold=False, center=False):
    font(ctx, family, size, bold)
    w = text_w(ctx, text)
    ctx.set_source_rgba(*col, a)
    ctx.move_to(x - w / 2 if center else x, y)
    ctx.show_text(text)
    return w


# ---------- numbers ----------
def counter(ctx, t, start, dur, frm, to, fmt, x, y, size=220, col=LIME, center=False):
    """A number that races from frm to to, then slams onto its final value."""
    if t < start:
        return False
    p = ease_in_out(prog(t, start, dur))
    v = frm + (to - frm) * p
    land = back_out(prog(t, start + dur, 0.35))
    sc = 1 + (1 - land) * 0.22 if p >= 1 else 1.0
    font(ctx, HEAD, size)
    s = fmt(v)
    w = text_w(ctx, s)
    x0 = x - w / 2 if center else x
    if 0 < p < 1:
        for off in (-40, 40):
            ctx.set_source_rgba(*col, 0.12)
            ctx.move_to(x0, y + off)
            ctx.show_text(fmt(v * 0.97 if off < 0 else v * 1.02))
    ctx.save()
    cx, cy = x0 + w / 2, y - size * 0.35
    ctx.translate(cx, cy)
    ctx.scale(sc, sc)
    ctx.translate(-cx, -cy)
    ctx.set_source_rgb(*col)
    ctx.move_to(x0, y)
    ctx.show_text(s)
    ctx.restore()
    return p >= 1


def money(v, prefix="$", suffix=""):
    return f"{prefix}{v:,.0f}{suffix}"


# ---------- people ----------
def person(ctx, x, y, s=1.0, col=INK, a=1.0):
    _push(ctx, x, y, s)
    ctx.arc(0, -46, 22, 0, 2 * math.pi)
    fill(ctx, col, a)
    rounded(ctx, -30, -18, 60, 58, 26)
    fill(ctx, col, a)
    ctx.restore()


def people_grid(ctx, t, n, x0, y0, cols, gap=86, start=0.0, stagger=0.04, col=INK, s=1.0):
    for i in range(n):
        r, c = divmod(i, cols)
        p = pop(t, start + i * stagger, 0.3)
        if p > 0.01:
            person(ctx, x0 + c * gap, y0 + r * gap * 1.15, s * p, col)


# ---------- money ----------
def banknote(ctx, x, y, w=220, rot=0.0, a=1.0):
    h = w * 0.5
    _push(ctx, x, y, 1, rot)
    rounded(ctx, -w / 2, -h / 2, w, h, 10)
    fill(ctx, (0.55, 0.78, 0.45), a)
    rounded(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 8)
    stroke(ctx, (0.30, 0.52, 0.25), 4, a)
    ctx.arc(0, 0, h * 0.26, 0, 2 * math.pi)
    stroke(ctx, (0.30, 0.52, 0.25), 4, a)
    ctx.restore()


def money_rain(ctx, t, start, n=14, seed=3):
    if t < start:
        return
    for i in range(n):
        ph = (i * 0.37 + seed) % 1
        e = t - start - ph * 0.6
        if e < 0:
            continue
        x = 120 + (i * 151 + seed * 97) % (W - 240)
        y = -100 + e * 900
        if y > H:
            continue
        banknote(ctx, x + 40 * math.sin(e * 3 + i), y, 170, 0.6 * math.sin(e * 2 + i), 0.9)


def coin(ctx, x, y, r, symbol="", col=YELLOW, a=1.0):
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    fill(ctx, col, a)
    ctx.arc(x, y, r * 0.78, 0, 2 * math.pi)
    stroke(ctx, (0, 0, 0), max(2, r * 0.06), 0.25 * a)
    if symbol == "₿":  # the font has no bitcoin sign: draw a B with two strokes through it
        font(ctx, HEAD, r * 1.0)
        w = text_w(ctx, "B")
        ctx.set_source_rgba(0.35, 0.25, 0.05, a)
        ctx.move_to(x - w / 2, y + r * 0.36)
        ctx.show_text("B")
        for dx in (-0.12, 0.08):
            ctx.rectangle(x + dx * r, y - r * 0.62, r * 0.07, r * 1.24)
        ctx.fill()
        return
    if symbol:
        font(ctx, HEAD, r * 1.0)
        w = text_w(ctx, symbol)
        ctx.set_source_rgba(0.35, 0.25, 0.05, a)
        ctx.move_to(x - w / 2, y + r * 0.36)
        ctx.show_text(symbol)


# ---------- stamps, tags, arrows ----------
def stamp(ctx, t, start, word, x=CX, y=1150, col=LIME, size=170, rot=-0.2):
    p = prog(t, start, 0.25)
    if p <= 0:
        return
    s = 1 + (1 - ease_out(p)) * 1.6
    font(ctx, HEAD, size)
    tw = text_w(ctx, word)
    w, h = tw + size * 0.8, size * 1.35
    _push(ctx, x, y, s, rot)
    ctx.set_source_rgba(*BG, 0.55 * p)
    rounded(ctx, -w / 2, -h / 2, w, h, 28)
    ctx.fill()
    rounded(ctx, -w / 2, -h / 2, w, h, 28)
    stroke(ctx, col, 14, p)
    ctx.set_source_rgba(*col, p)
    ctx.move_to(-tw / 2, size * 0.36)
    ctx.show_text(word)
    ctx.restore()


def arrow(ctx, x1, y1, x2, y2, f=1.0, col=LIME, w=12):
    ctx.new_path()
    if f <= 0:
        return
    xe, ye = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x1, y1)
    ctx.line_to(xe, ye)
    stroke(ctx, col, w)
    ang = math.atan2(ye - y1, xe - x1)
    for s in (-1, 1):
        ctx.move_to(xe, ye)
        ctx.line_to(xe - 40 * math.cos(ang + s * 0.5), ye - 40 * math.sin(ang + s * 0.5))
    stroke(ctx, col, w)


def timeline(ctx, t, items, y=1150, start=0.2, step=0.45, x0=LEFT + 30, x1=W - LEFT - 30):
    """items: [(year, caption)]. Dots pop along a line in order; the last is lime."""
    ctx.new_path()
    n = len(items)
    f = ease_out(prog(t, start, step * n))
    ctx.move_to(x0, y)
    ctx.line_to(x0 + (x1 - x0) * f, y)
    stroke(ctx, INK, 6, 0.4)
    for i, (yr, cap) in enumerate(items):
        x = x0 + (x1 - x0) * (i / max(1, n - 1))
        p = pop(t, start + i * step, 0.3)
        if p <= 0.01:
            continue
        last = i == n - 1
        ctx.arc(x, y, 22 * p, 0, 2 * math.pi)
        fill(ctx, LIME if last else INK)
        label(ctx, str(yr), x, y - 50, 52, LIME if last else INK, p, HEAD, True, center=True)
        for k, line in enumerate(cap.split("\n")):
            label(ctx, line, x, y + 80 + k * 48, 38, INK, 0.85 * p, center=True)


def bars(ctx, t, items, x=LEFT, y=900, width=W - 2 * LEFT, bar_h=90, gap=170, start=0.2):
    """items: [(label, fraction 0..1, colour)]. Horizontal bars that grow."""
    for i, (lab, frac, col) in enumerate(items):
        yy = y + i * gap
        a = ease_out(prog(t, start + i * 0.25, 0.3))
        if a <= 0:
            continue
        label(ctx, lab, x, yy - 24, 44, INK, a)
        rounded(ctx, x, yy, width, bar_h, bar_h / 2)
        fill(ctx, INK, 0.1 * a)
        f = ease_out(prog(t, start + i * 0.25 + 0.15, 0.7)) * frac
        if f > 0.01:
            rounded(ctx, x, yy, max(bar_h, width * f), bar_h, bar_h / 2)
            fill(ctx, col)


# ---------- buildings and vehicles ----------
def garage(ctx, x, y, s=1.0, door=0.0, glow=0.0):
    """A small house with a garage; door 0 = shut, 1 = open (light inside)."""
    _push(ctx, x, y, s)
    ctx.move_to(-300, -120)
    ctx.line_to(0, -330)
    ctx.line_to(300, -120)
    ctx.close_path()
    fill(ctx, (0.35, 0.33, 0.36))
    ctx.rectangle(-260, -120, 520, 320)
    fill(ctx, (0.80, 0.76, 0.68))
    ctx.rectangle(-180, -10, 360, 210)
    fill(ctx, (0.12, 0.12, 0.13))
    if glow > 0:
        g = cairo.RadialGradient(0, 120, 10, 0, 120, 260)
        g.add_color_stop_rgba(0, *LIME, 0.6 * glow)
        g.add_color_stop_rgba(1, *LIME, 0)
        ctx.set_source(g)
        ctx.rectangle(-180, -10, 360, 210)
        ctx.fill()
    dh = 210 * (1 - door)
    for k in range(int(dh // 35) + 1):
        hh = min(35, dh - k * 35)
        if hh <= 0:
            break
        ctx.rectangle(-180, -10 + k * 35, 360, hh - 4)
        fill(ctx, (0.62, 0.60, 0.58))
    ctx.restore()


def building(ctx, x, y, w, h, col=(0.28, 0.28, 0.32), lit=1.0, t=0.0):
    ctx.new_path()
    ctx.rectangle(x - w / 2, y - h, w, h)
    fill(ctx, col)
    cols, rows = max(2, int(w // 70)), max(2, int(h // 80))
    for r in range(rows):
        for c in range(cols):
            on = ((r * 7 + c * 3) % 5) / 5 < lit
            ctx.rectangle(x - w / 2 + 22 + c * (w - 44) / cols, y - h + 26 + r * (h - 40) / rows, (w - 44) / cols - 18, (h - 40) / rows - 24)
            fill(ctx, YELLOW if on else (0.18, 0.18, 0.2), 0.85 if on else 1)


def wheel(ctx, x, y, r, rot):
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    fill(ctx, (0.08, 0.08, 0.09))
    ctx.arc(x, y, r * 0.5, 0, 2 * math.pi)
    fill(ctx, (0.6, 0.6, 0.6))
    for k in range(4):
        a = rot + k * math.pi / 2
        ctx.move_to(x, y)
        ctx.line_to(x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a))
    stroke(ctx, (0.3, 0.3, 0.3), 4)


def old_car(ctx, x, y, s=1.0, col=(0.15, 0.15, 0.17), roll=0.0):
    """A generic early-1900s car, side view."""
    _push(ctx, x, y, s)
    rounded(ctx, -260, -120, 520, 110, 20)
    fill(ctx, col)
    rounded(ctx, -90, -260, 220, 150, 16)
    fill(ctx, col)
    ctx.rectangle(-70, -240, 80, 100)
    fill(ctx, (0.7, 0.85, 0.95), 0.7)
    ctx.rectangle(-240, -100, 480, 12)
    fill(ctx, LIME)
    wheel(ctx, -170, -5, 70, roll)
    wheel(ctx, 180, -5, 70, roll)
    ctx.restore()


def hatchback(ctx, x, y, s=1.0, col=(0.85, 0.85, 0.88), roll=0.0, boot=0.0):
    """A generic 1960s car, side view. boot 0..1 lifts the boot lid at the back (left)."""
    _push(ctx, x, y, s)
    rounded(ctx, -300, -130, 600, 120, 40)
    fill(ctx, col)
    ctx.move_to(-170, -130)
    ctx.line_to(-110, -230)
    ctx.line_to(120, -230)
    ctx.line_to(190, -130)
    ctx.close_path()
    fill(ctx, col)
    ctx.move_to(-140, -135)
    ctx.line_to(-100, -210)
    ctx.line_to(100, -210)
    ctx.line_to(150, -135)
    ctx.close_path()
    fill(ctx, (0.6, 0.78, 0.9), 0.8)
    if boot > 0:
        ctx.save()
        ctx.translate(-300, -130)
        ctx.rotate(-boot * 1.1)
        rounded(ctx, 0, -14, 150, 28, 10)
        fill(ctx, col)
        ctx.restore()
        ctx.rectangle(-290, -128, 130, 40)
        fill(ctx, (0.1, 0.1, 0.1))
    wheel(ctx, -190, -10, 62, roll)
    wheel(ctx, 200, -10, 62, roll)
    ctx.restore()


def van(ctx, x, y, s=1.0, col=(0.30, 0.55, 0.85), roll=0.0):
    """A generic 1970s camper van, side view."""
    _push(ctx, x, y, s)
    rounded(ctx, -300, -330, 600, 320, 60)
    fill(ctx, col)
    rounded(ctx, -300, -330, 600, 150, 60)
    fill(ctx, CREAM)
    for k in range(3):
        rounded(ctx, -240 + k * 160, -300, 130, 100, 14)
        fill(ctx, (0.5, 0.7, 0.85), 0.9)
    wheel(ctx, -180, 0, 64, roll)
    wheel(ctx, 190, 0, 64, roll)
    ctx.restore()


# ---------- everyday objects ----------
def product_box(ctx, x, y, w, h, col, title, sub="", rot=0.0, a=1.0):
    """A generic cereal/packaging box with a title written on it."""
    _push(ctx, x, y, 1, rot)
    rounded(ctx, -w / 2, -h / 2, w, h, 12)
    fill(ctx, col, a)
    ctx.rectangle(-w / 2, -h / 2, w, h * 0.16)
    fill(ctx, (1, 1, 1), 0.25 * a)
    font(ctx, HEAD, w * 0.17)
    for k, line in enumerate(title.split("\n")):
        tw = text_w(ctx, line)
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.move_to(-tw / 2, -h * 0.12 + k * w * 0.19)
        ctx.show_text(line)
    if sub:
        font(ctx, BODY, w * 0.09)
        tw = text_w(ctx, sub)
        ctx.set_source_rgba(1, 1, 1, 0.85 * a)
        ctx.move_to(-tw / 2, h * 0.36)
        ctx.show_text(sub)
    ctx.arc(0, h * 0.18, w * 0.2, 0, 2 * math.pi)  # bowl
    fill(ctx, (1, 1, 1), 0.9 * a)
    ctx.restore()


def calculator(ctx, x, y, s=1.0, rot=0.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -120, -200, 240, 400, 24)
    fill(ctx, (0.15, 0.15, 0.16))
    rounded(ctx, -95, -175, 190, 80, 8)
    fill(ctx, (0.75, 0.2, 0.2), 0.9)
    for r in range(5):
        for c in range(4):
            rounded(ctx, -95 + c * 50, -70 + r * 52, 40, 38, 8)
            fill(ctx, CREAM if r else YELLOW)
    ctx.restore()


def circuit_board(ctx, x, y, s=1.0):
    _push(ctx, x, y, s)
    rounded(ctx, -300, -200, 600, 400, 14)
    fill(ctx, (0.12, 0.42, 0.25))
    for r in range(4):
        for c in range(6):
            ctx.rectangle(-260 + c * 88, -160 + r * 88, 60, 34)
            fill(ctx, (0.08, 0.08, 0.09))
    ctx.set_line_width(3)
    for k in range(10):
        ctx.move_to(-280, -180 + k * 38)
        ctx.line_to(280, -180 + k * 38)
    stroke(ctx, (0.9, 0.75, 0.3), 3, 0.35)
    ctx.restore()


def playing_card(ctx, x, y, s=1.0, rot=0.0, col=RED, a=1.0):
    """A small Japanese-style flower card (generic flowers)."""
    _push(ctx, x, y, s, rot)
    rounded(ctx, -90, -140, 180, 280, 14)
    fill(ctx, (0.12, 0.12, 0.12), a)
    rounded(ctx, -78, -128, 156, 256, 10)
    fill(ctx, CREAM, a)
    for k in range(5):
        ang = k * 2 * math.pi / 5
        ctx.arc(20 * math.cos(ang), -20 + 20 * math.sin(ang), 18, 0, 2 * math.pi)
        fill(ctx, col, a)
    ctx.arc(0, -20, 10, 0, 2 * math.pi)
    fill(ctx, YELLOW, a)
    ctx.move_to(-60, 90)
    ctx.curve_to(-20, 40, 20, 130, 60, 70)
    stroke(ctx, (0.2, 0.5, 0.3), 8, a)
    ctx.restore()


def burger(ctx, x, y, s=1.0):
    _push(ctx, x, y, s)
    ctx.arc(0, -10, 150, math.pi, 2 * math.pi)
    fill(ctx, (0.85, 0.55, 0.2))
    rounded(ctx, -160, -10, 320, 26, 13)
    fill(ctx, (0.35, 0.65, 0.25))
    rounded(ctx, -150, 14, 300, 50, 22)
    fill(ctx, (0.35, 0.2, 0.12))
    rounded(ctx, -150, 62, 300, 50, 20)
    fill(ctx, (0.85, 0.55, 0.2))
    for k in range(6):
        ctx.arc(-80 + k * 32, -80 + (k % 2) * 20, 6, 0, 2 * math.pi)
        fill(ctx, CREAM)
    ctx.restore()


def pizza(ctx, x, y, r, slices_left=8, rot=0.0):
    _push(ctx, x, y, 1, rot)
    step = 2 * math.pi / 8
    for k in range(slices_left):
        ctx.move_to(0, 0)
        ctx.arc(0, 0, r, k * step, (k + 1) * step - 0.03)
        ctx.close_path()
        fill(ctx, (0.88, 0.6, 0.25))
        ctx.move_to(0, 0)
        ctx.arc(0, 0, r * 0.86, k * step + 0.02, (k + 1) * step - 0.05)
        ctx.close_path()
        fill(ctx, (0.98, 0.82, 0.35))
        mid = k * step + step / 2
        ctx.arc(r * 0.55 * math.cos(mid), r * 0.55 * math.sin(mid), r * 0.09, 0, 2 * math.pi)
        fill(ctx, (0.8, 0.2, 0.15))
    ctx.restore()


def trainer(ctx, x, y, s=1.0, col=INK, accent=LIME, rot=0.0):
    """A generic running shoe, side view (no logo)."""
    _push(ctx, x, y, s, rot)
    ctx.move_to(-200, 40)
    ctx.curve_to(-210, -40, -150, -90, -60, -90)
    ctx.line_to(20, -60)
    ctx.curve_to(110, -40, 200, -20, 210, 30)
    ctx.line_to(210, 50)
    ctx.line_to(-200, 50)
    ctx.close_path()
    fill(ctx, col)
    rounded(ctx, -210, 40, 430, 40, 18)
    fill(ctx, accent)
    for k in range(3):
        ctx.move_to(-110 + k * 34, -70 + k * 6)
        ctx.line_to(-80 + k * 34, -40 + k * 6)
    stroke(ctx, (0.3, 0.3, 0.3), 6)
    ctx.restore()


def printer(ctx, x, y, s=1.0, paper=0.0):
    _push(ctx, x, y, s)
    rounded(ctx, -260, -120, 520, 200, 28)
    fill(ctx, (0.85, 0.85, 0.88))
    rounded(ctx, -200, -170, 400, 60, 12)
    fill(ctx, (0.7, 0.7, 0.74))
    if paper > 0:
        ctx.rectangle(-150, 60, 300, 220 * paper)
        fill(ctx, (1, 1, 1))
    ctx.rectangle(-200, 60, 400, 18)
    fill(ctx, (0.3, 0.3, 0.32))
    ctx.arc(200, -60, 14, 0, 2 * math.pi)
    fill(ctx, LIME)
    ctx.restore()


def ink_cartridge(ctx, x, y, s=1.0, col=(0.1, 0.65, 0.85), rot=0.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -70, -110, 140, 220, 16)
    fill(ctx, (0.2, 0.2, 0.22))
    rounded(ctx, -50, -40, 100, 110, 10)
    fill(ctx, col)
    ctx.move_to(0, -90)
    ctx.curve_to(30, -50, 30, -30, 0, -20)
    ctx.curve_to(-30, -30, -30, -50, 0, -90)
    fill(ctx, col)
    ctx.restore()


def chat_bubble(ctx, x, y, w, h, text, col=LIME, tcol=BG, left_tail=True, a=1.0, size=44):
    ctx.new_path()
    rounded(ctx, x, y, w, h, 34)
    fill(ctx, col, a)
    tx = x + 40 if left_tail else x + w - 40
    ctx.move_to(tx - 20, y + h - 2)
    ctx.line_to(tx + (-40 if left_tail else 40), y + h + 34)
    ctx.line_to(tx + 20, y + h - 2)
    ctx.close_path()
    fill(ctx, col, a)
    label(ctx, text, x + 36, y + h / 2 + size * 0.36, size, tcol, a, BODY, True)


def scissors(ctx, x, y, s=1.0, open_=0.3, rot=0.0):
    _push(ctx, x, y, s, rot)
    for sg in (-1, 1):
        ctx.save()
        ctx.rotate(sg * open_)
        ctx.move_to(0, 0)
        ctx.line_to(260, sg * 10)
        ctx.line_to(240, sg * 30)
        ctx.close_path()
        fill(ctx, (0.8, 0.82, 0.85))
        ctx.arc(-90, sg * 50, 45, 0, 2 * math.pi)
        stroke(ctx, LIME, 18)
        ctx.restore()
    ctx.arc(0, 0, 10, 0, 2 * math.pi)
    fill(ctx, DARK)
    ctx.restore()


def coffee_bag(ctx, x, y, s=1.0, rot=0.0):
    _push(ctx, x, y, s, rot)
    ctx.move_to(-130, -200)
    ctx.line_to(130, -200)
    ctx.line_to(150, 200)
    ctx.line_to(-150, 200)
    ctx.close_path()
    fill(ctx, (0.45, 0.32, 0.22))
    rounded(ctx, -100, -60, 200, 150, 12)
    fill(ctx, CREAM)
    for k in range(3):
        ctx.save()
        ctx.translate(-40 + k * 40, 15)
        ctx.scale(1, 1.4)
        ctx.arc(0, 0, 14, 0, 2 * math.pi)
        ctx.restore()
        fill(ctx, (0.3, 0.2, 0.12))
    ctx.restore()


def coffee_cup(ctx, x, y, s=1.0, steam_t=0.0):
    _push(ctx, x, y, s)
    ctx.move_to(-110, -130)
    ctx.line_to(110, -130)
    ctx.line_to(85, 150)
    ctx.line_to(-85, 150)
    ctx.close_path()
    fill(ctx, CREAM)
    rounded(ctx, -125, -160, 250, 40, 12)
    fill(ctx, DARK)
    rounded(ctx, -100, -20, 200, 70, 8)
    fill(ctx, LIME)
    for k in range(3):
        ctx.move_to(-40 + k * 40, -180)
        for j in range(6):
            ctx.line_to(-40 + k * 40 + 12 * math.sin(steam_t * 4 + j + k), -180 - j * 20)
        stroke(ctx, INK, 6, 0.5)
    ctx.restore()


def hotdog(ctx, x, y, s=1.0):
    _push(ctx, x, y, s)
    rounded(ctx, -230, -40, 460, 110, 55)
    fill(ctx, (0.9, 0.7, 0.4))
    rounded(ctx, -250, -70, 500, 70, 35)
    fill(ctx, (0.75, 0.3, 0.2))
    ctx.move_to(-200, -40)
    for k in range(13):
        ctx.line_to(-200 + k * 33, -50 + (12 if k % 2 else -4))
    stroke(ctx, YELLOW, 10)
    ctx.restore()


def soda_cup(ctx, x, y, s=1.0):
    _push(ctx, x, y, s)
    ctx.move_to(-90, -150)
    ctx.line_to(90, -150)
    ctx.line_to(70, 150)
    ctx.line_to(-70, 150)
    ctx.close_path()
    fill(ctx, RED)
    rounded(ctx, -100, -175, 200, 35, 10)
    fill(ctx, CREAM)
    ctx.rectangle(20, -300, 14, 140)
    fill(ctx, CREAM)
    ctx.restore()


def phone_slab(ctx, x, y, s=1.0, screen=LIME, rot=0.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -150, -300, 300, 600, 44)
    fill(ctx, DARK)
    rounded(ctx, -132, -270, 264, 540, 28)
    fill(ctx, screen)
    ctx.restore()


def music_bars(ctx, x, y, t, n=7, w=40, h=220, col=LIME):
    ctx.new_path()
    for k in range(n):
        hh = h * (0.3 + 0.7 * abs(math.sin(t * 5 + k * 0.9)))
        rounded(ctx, x + k * (w + 16), y - hh, w, hh, w / 2)
        fill(ctx, col)


def fish(ctx, x, y, s=1.0, rot=0.0, col=(0.75, 0.68, 0.55)):
    _push(ctx, x, y, s, rot)
    ctx.save()
    ctx.scale(1, 0.45)
    ctx.arc(0, 0, 160, 0, 2 * math.pi)
    ctx.restore()
    fill(ctx, col)
    ctx.move_to(140, 0)
    ctx.line_to(240, -70)
    ctx.line_to(240, 70)
    ctx.close_path()
    fill(ctx, col)
    ctx.arc(-100, -14, 12, 0, 2 * math.pi)
    fill(ctx, DARK)
    for k in range(4):
        ctx.move_to(-40 + k * 40, -40)
        ctx.line_to(-20 + k * 40, 0)
        ctx.line_to(-40 + k * 40, 40)
    stroke(ctx, (0.5, 0.45, 0.35), 5)
    ctx.restore()


def noodle_bowl(ctx, x, y, s=1.0, t=0.0):
    _push(ctx, x, y, s)
    for k in range(6):
        ctx.move_to(-120 + k * 45, -40)
        for j in range(8):
            ctx.line_to(-120 + k * 45 + 14 * math.sin(j + k + t * 3), -40 - j * 14)
        stroke(ctx, YELLOW, 9)
    ctx.arc(0, -40, 190, 0, math.pi)
    fill(ctx, RED)
    rounded(ctx, -200, -52, 400, 24, 12)
    fill(ctx, CREAM)
    ctx.restore()


def search_bar(ctx, x, y, w, text, typed=1.0, caret=True, t=0.0):
    ctx.new_path()
    rounded(ctx, x, y, w, 120, 60)
    fill(ctx, (0.95, 0.95, 0.95))
    ctx.arc(x + 70, y + 55, 26, 0, 2 * math.pi)
    stroke(ctx, (0.4, 0.4, 0.4), 8)
    ctx.move_to(x + 88, y + 74)
    ctx.line_to(x + 108, y + 94)
    stroke(ctx, (0.4, 0.4, 0.4), 8)
    n = int(len(text) * clamp(typed))
    s = text[:n]
    font(ctx, HEAD, 64)
    ctx.set_source_rgb(0.1, 0.1, 0.1)
    ctx.move_to(x + 140, y + 82)
    ctx.show_text(s)
    if caret and (t * 2) % 1 < 0.6:
        cx = x + 140 + text_w(ctx, s) + 6
        ctx.rectangle(cx, y + 30, 6, 64)
        fill(ctx, (0.1, 0.1, 0.1))


def film_camera(ctx, x, y, s=1.0, t=0.0):
    _push(ctx, x, y, s)
    rounded(ctx, -200, -100, 320, 220, 20)
    fill(ctx, DARK)
    ctx.move_to(120, -20)
    ctx.line_to(240, -80)
    ctx.line_to(240, 100)
    ctx.line_to(120, 40)
    ctx.close_path()
    fill(ctx, (0.3, 0.3, 0.32))
    for k, cx in enumerate((-120, 20)):
        ctx.arc(cx, -170, 80, 0, 2 * math.pi)
        stroke(ctx, (0.5, 0.5, 0.52), 14)
        for j in range(3):
            a = t * 4 + j * 2.1
            ctx.move_to(cx, -170)
            ctx.line_to(cx + 70 * math.cos(a), -170 + 70 * math.sin(a))
        stroke(ctx, (0.5, 0.5, 0.52), 8)
    ctx.restore()


def gamepad(ctx, x, y, s=1.0, rot=0.0):
    _push(ctx, x, y, s, rot)
    rounded(ctx, -240, -110, 480, 220, 110)
    fill(ctx, (0.3, 0.3, 0.34))
    ctx.rectangle(-170, -20, 100, 34)
    fill(ctx, DARK)
    ctx.rectangle(-137, -54, 34, 100)
    fill(ctx, DARK)
    for (bx, by, c) in ((120, -40, LIME), (170, 0, RED), (120, 40, BLUE), (70, 0, YELLOW)):
        ctx.arc(bx, by, 22, 0, 2 * math.pi)
        fill(ctx, c)
    ctx.restore()


def book(ctx, x, y, w=300, h=70, col=BLUE, rot=0.0):
    _push(ctx, x, y, 1, rot)
    rounded(ctx, -w / 2, -h / 2, w, h, 8)
    fill(ctx, col)
    ctx.rectangle(-w / 2 + 12, -h / 2 + 10, w - 24, 10)
    fill(ctx, CREAM, 0.6)
    ctx.restore()


def drumstick(ctx, x, y, s=1.0, rot=0.0):
    _push(ctx, x, y, s, rot)
    ctx.save()
    ctx.scale(1.25, 1)
    ctx.arc(0, 0, 110, 0, 2 * math.pi)
    ctx.restore()
    fill(ctx, (0.8, 0.5, 0.2))
    rounded(ctx, 110, -22, 140, 44, 22)
    fill(ctx, CREAM)
    ctx.arc(255, -24, 26, 0, 2 * math.pi)
    ctx.arc(255, 24, 26, 0, 2 * math.pi)
    fill(ctx, CREAM)
    for k in range(5):
        ctx.arc(-60 + k * 30, -30 + (k % 2) * 40, 10, 0, 2 * math.pi)
        fill(ctx, (0.6, 0.35, 0.12))
    ctx.restore()


def road(ctx, y, t, speed=600):
    ctx.new_path()
    ctx.rectangle(0, y, W, 120)
    fill(ctx, (0.2, 0.2, 0.22))
    off = (t * speed) % 160
    for k in range(-1, 9):
        ctx.rectangle(k * 160 - off, y + 54, 90, 12)
        fill(ctx, INK, 0.7)


def sparkle(ctx, x, y, r, t, start, col=LIME):
    ctx.new_path()
    p = prog(t, start, 0.5)
    if p <= 0 or p >= 1:
        return
    for k in range(8):
        a = k * math.pi / 4
        d = r * ease_out(p)
        ctx.move_to(x + 0.4 * d * math.cos(a), y + 0.4 * d * math.sin(a))
        ctx.line_to(x + d * math.cos(a), y + d * math.sin(a))
    stroke(ctx, col, 8, 1 - p)
