from art2 import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-28-youtube.mp4"
SLOW = 1.0
D = [1.8, 2.8, 3.0, 3.1, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "YouTube started as a [dating] site.", tease="Seriously...", tag="BEFORE THEY WERE FAMOUS", size=130)


def s2(ctx, t, d):
    year(ctx, t, 2005, "14 FEBRUARY", "The site goes live. Slogan: [\"Tune in, Hook up.\"]")


def s3(ctx, t, d):
    words_in(ctx, W_("They offered people [$20] to post a dating video..."), LEFT, 460, 96, t, 0.0, stagger=0.06)
    banknote(ctx, CX, 1100 + drop_in(t, 0.4, 700), 420, 0.1 * math.sin(t * 3))
    stamp(ctx, t, 1.7, "NO TAKERS", CX, 1150, col=RED, size=110, rot=-0.14)


def s4(ctx, t, d):
    words_in(ctx, W_("So they let people upload [anything.]"), LEFT, 460, 104, t, 0.0, stagger=0.06)
    titles = ["Me at the zoo", "Cat videos", "Music", "Gaming"]
    for i, ti in enumerate(titles):
        p = pop(t, 0.5 + i * 0.25, 0.35)
        if p <= 0.01:
            continue
        r, c = divmod(i, 2)
        x, y = LEFT + c * 460, 820 + r * 330
        ctx.save()
        ctx.translate(x + 210, y + 140)
        ctx.scale(p, p)
        ctx.translate(-(x + 210), -(y + 140))
        video_window(ctx, x, y, 420, 280, t + i, 1, ti)
        ctx.restore()


def s5(ctx, t, d):
    cta(ctx, t, "What do you watch most on [YouTube?]", ["Podcasts", "Gaming", "Football", "Music"], q_size=118)


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[2] + 1.72, 1.0)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 0.55, "pop")] + YEAR_SFX(T[1])
       + [(T[2] + 0.4, "whoosh"), (T[2] + 1.7, "buzz")]
       + [(T[3] + 0.5 + i * 0.25, "pop") for i in range(4)] + [(T[3] + 1.8, "ding")]
       + CTA_SFX(T[4], 4))
