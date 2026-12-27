from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-14-whatsapp.mp4"
SLOW = 1.0
D = [1.8, 2.8, 2.9, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "55 employees. [$19 billion.]", tease="Guess which app...", tag="CRAZY NUMBERS", size=130)


def s2(ctx, t, d):
    pill(ctx, "2014", LEFT, 430, size=40, scale=pop(t, 0.0))
    words_in(ctx, W_("Facebook bought WhatsApp for..."), LEFT, 640, 96, t, 0.1, stagger=0.06)
    money_rain(ctx, t, 0.3, 20, 6)
    counter(ctx, t, 0.3, 1.2, 0, 19e9, money, CX, 1080, 96, LIME, center=True)


def s3(ctx, t, d):
    words_in(ctx, W_("It had just [55] employees."), LEFT, 500, 110, t, 0.0, stagger=0.08)
    people_grid(ctx, t, 55, LEFT + 50, 860, 11, 88, 0.4, 0.022, INK, 0.75)
    if t > 1.9:
        label(ctx, "That's about $345 million each", LEFT, 1460, 48, LIME, ease_out(prog(t, 1.9, 0.3)), BODY, True)


def s4(ctx, t, d):
    words_in(ctx, W_("Paid in [cash] and [stock.]"), LEFT, 500, 110, t, 0.0, stagger=0.08)
    msgs = [("Did they really pay that?", (0.25, 0.25, 0.28), INK, True, 0.4),
            ("$19 BILLION.", LIME, BG, False, 0.9),
            ("For a chat app?!", (0.25, 0.25, 0.28), INK, True, 1.4),
            ("The one you use daily.", LIME, BG, False, 1.9)]
    for i, (txt, col, tcol, left, st) in enumerate(msgs):
        p = pop(t, st, 0.3)
        if p <= 0.01:
            continue
        font(ctx, BODY, 46, True)
        w = text_w(ctx, txt) + 80
        x = LEFT if left else W - LEFT - w
        ctx.save()
        cx, cy = x + w / 2, 820 + i * 160 + 50
        ctx.translate(cx, cy)
        ctx.scale(p, p)
        ctx.translate(-cx, -cy)
        chat_bubble(ctx, x, 820 + i * 160, w, 100, txt, col, tcol, left, 1, 46)
        ctx.restore()


def s5(ctx, t, d):
    cta(ctx, t, "Best tech deal ever, or [overpaid?]", ["Bargain", "Overpaid", "Genius move"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 1.52, 1.0), (T[3] + 0.92, 0.6)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.3, "riser")] + [(T[1] + 0.3 + i * 0.08, "tick") for i in range(15)] + [(T[1] + 1.5, "boom")]
       + [(T[2] + 0.4 + i * 0.12, "pop") for i in range(12)] + [(T[2] + 1.9, "ding")]
       + [(T[3] + s, "pop") for s in (0.4, 0.9, 1.4, 1.9)]
       + CTA_SFX(T[4], 3))
