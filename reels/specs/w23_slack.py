from art import *
from parts import hook, cta, CTA_SFX

OUT_NAME = "reel-23-slack.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.1, 3.0, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Slack was a failed video [game.]", tease="Here's how...", tag="BEFORE THEY WERE FAMOUS", size=130)


def s2(ctx, t, d):
    words_in(ctx, W_("The team built an online game called [Glitch.]"), LEFT, 480, 96, t, 0.0, stagger=0.06)
    gamepad(ctx, CX, 1120, 1.5 * pop(t, 0.4, 0.45), 0.06 * math.sin(t * 4))
    stamp(ctx, t, 1.5, "SHUT DOWN 2012", CX, 1150, size=90)


def s3(ctx, t, d):
    words_in(ctx, W_("But the chat tool they used to [work] together..."), LEFT, 460, 92, t, 0.0, stagger=0.06)
    msgs = [("Hey team!", (0.25, 0.25, 0.28), INK, True, 0.6),
            ("On it", LIME, BG, False, 1.1),
            ("Shipped!", (0.25, 0.25, 0.28), INK, True, 1.6)]
    for i, (txt, col, tcol, left, st) in enumerate(msgs):
        p = pop(t, st, 0.3)
        if p <= 0.01:
            continue
        font(ctx, BODY, 46, True)
        w = text_w(ctx, txt) + 80
        x = LEFT if left else W - LEFT - w
        cx, cy = x + w / 2, 900 + i * 170 + 50
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(p, p)
        ctx.translate(-cx, -cy)
        chat_bubble(ctx, x, 900 + i * 170, w, 100, txt, col, tcol, left, 1, 46)
        ctx.restore()


def s4(ctx, t, d):
    words_in(ctx, W_("...became [Slack.] Salesforce later bought it for"), LEFT, 460, 92, t, 0.0, stagger=0.06)
    money_rain(ctx, t, 0.6, 18, 9)
    counter(ctx, t, 0.6, 1.1, 0, 27.7, lambda v: f"${v:.1f} billion", CX, 1150, 150, LIME, center=True)


def s5(ctx, t, d):
    cta(ctx, t, "Slack or [Teams?]", ["Slack", "Teams", "WhatsApp group"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 1.52, 1.0), (T[3] + 1.72, 1.0)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")]
       + [(T[1] + 0.4, "pop"), (T[1] + 1.5, "boom")]
       + [(T[2] + s, "pop") for s in (0.6, 1.1, 1.6)]
       + [(T[3] + 0.6, "riser")] + [(T[3] + 0.6 + i * 0.07, "tick") for i in range(15)] + [(T[3] + 1.7, "boom"), (T[3] + 1.9, "ding")]
       + CTA_SFX(T[4], 3))
