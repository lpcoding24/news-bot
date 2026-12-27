"""Reusable scenes for Success Behind It Reels: hook, year counter and comment prompt."""
import math
from reel import *


def hook(ctx, t, text, tease="Guess what it was...", tag="BEFORE THEY WERE FAMOUS", size=138, y=820):
    """Hook-first: the payoff is fully on screen on frame 1 (also the cover frame), with a quick punch."""
    pill(ctx, tag, LEFT, y - 260, alpha=1.0, scale=1.0)
    k = 1 + 0.07 * (1 - ease_out(prog(t, 0.0, 0.25)))
    ctx.save()
    ctx.translate(LEFT, y)
    ctx.scale(k, k)
    ctx.translate(-LEFT, -y)
    bottom = words_in(ctx, W_(text), LEFT, y, size, t, -1.0, stagger=0.0)
    ctx.restore()
    a = ease_out(prog(t, 0.35, 0.25))
    font(ctx, BODY, 56)
    ctx.set_source_rgba(*INK, a)
    ctx.move_to(LEFT, bottom + 60)
    ctx.show_text(tease)
    q = elastic_out(prog(t, 0.55, 0.6))
    if q > 0.01:
        ctx.save()
        ctx.translate(W - LEFT - 120, bottom + 150)
        kk = q * (1 + 0.06 * math.sin(t * 10))
        ctx.scale(kk, kk)
        ctx.rotate(0.12 * math.sin(t * 4))
        font(ctx, HEAD, 260)
        ctx.set_source_rgb(*LIME)
        ctx.move_to(-70, 90)
        ctx.show_text("?")
        ctx.restore()


def year(ctx, t, target, label, text, start_year=2026, suffix="", y=840):
    """Numbers tick back in time and slam onto the target year, then a label pill and a line of text."""
    p = ease_in_out(prog(t, 0.0, 0.95))
    v = start_year - (start_year - target) * p
    font(ctx, HEAD, 330)
    if 0 < p < 1:
        for k, off in enumerate((-60, -30, 30)):
            ctx.set_source_rgba(*LIME, 0.12)
            ctx.move_to(LEFT - 12, y + off)
            ctx.show_text(str(round(v + (k - 1) * 3)))
    land = back_out(prog(t, 0.95, 0.35))
    sc = 1 + (1 - land) * 0.25 if t >= 0.95 else 1
    ctx.save()
    ctx.translate(LEFT + 300, y - 100)
    ctx.scale(sc, sc)
    ctx.translate(-(LEFT + 300), -(y - 100))
    ctx.set_source_rgb(*LIME)
    ctx.move_to(LEFT - 12, y)
    ctx.show_text(str(round(v)) + (suffix if p >= 1 else ""))
    ctx.restore()
    pill(ctx, label, LEFT, y + 60, alpha=clamp((t - 1.0) * 5), size=34, scale=back_out(prog(t, 1.0, 0.3)))
    return words_in(ctx, W_(text), LEFT, y + 270, 88, t, 1.15, stagger=0.06)


YEAR_SFX = lambda T: [(T + i * 0.075, "tick") for i in range(13)] + [(T + 0.95, "boom"), (T + 1.0, "pop")]


def cta(ctx, t, question, chips, follow_y=1390, q_y=540, q_size=128, note="Drop yours in the comments"):
    bottom = words_in(ctx, W_(question), LEFT, q_y, q_size, t, 0.0, stagger=0.08)
    x, y = LEFT, bottom + 40
    for i, label in enumerate(chips):
        st = i * 0.15
        p = back_out(prog(t, 0.7 + st, 0.3))
        font(ctx, HEAD, 46)
        cw = text_w(ctx, label) + 60
        if x + cw > W - LEFT:
            x, y = LEFT, y + 110
        if p > 0.01:
            ctx.save()
            ctx.translate(x + cw / 2, y + 45 + 6 * math.sin(t * 4 + st * 20))
            ctx.scale(p, p)
            ctx.set_source_rgba(*INK, 0.1)
            rounded(ctx, -cw / 2, -45, cw, 90, 45)
            ctx.fill_preserve()
            ctx.set_source_rgba(*INK, 0.35)
            ctx.set_line_width(3)
            ctx.stroke()
            ctx.set_source_rgb(*INK)
            ctx.move_to(-cw / 2 + 30, 16)
            ctx.show_text(label)
            ctx.restore()
        x += cw + 22
    a = ease_out(prog(t, 1.4, 0.3))
    font(ctx, BODY, 50, bold=False)
    ctx.set_source_rgba(*INK, a)
    ctx.move_to(LEFT, y + 200)
    ctx.show_text(note)
    tw = text_w(ctx, note)
    ay = y + 180 + 12 * math.sin(t * 9) * a
    ax = LEFT + tw + 50
    ctx.set_source_rgba(*LIME, a)
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ax, ay - 30)
    ctx.line_to(ax, ay + 25)
    ctx.move_to(ax - 24, ay + 1)
    ctx.line_to(ax, ay + 25)
    ctx.line_to(ax + 24, ay + 1)
    ctx.stroke()
    b = back_out(prog(t, 1.9, 0.35))
    pill(ctx, "Follow @successbehindit", LEFT, follow_y, alpha=clamp((t - 1.9) * 5), size=40,
         scale=b * (1 + 0.04 * math.sin(t * 8)))


CTA_SFX = lambda T, n: [(T + 0.7 + i * 0.15, "pop") for i in range(n)] + [(T + 1.9, "ding")]
