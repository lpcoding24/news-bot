from art import *
from parts import hook, year, cta, YEAR_SFX, CTA_SFX

OUT_NAME = "reel-06-nintendo.mp4"
SLOW = 1.0
D = [1.8, 2.7, 2.8, 3.4, 2.8]
T = [sum(D[:i]) for i in range(len(D))]


def s1(ctx, t, d):
    hook(ctx, t, "Nintendo dates back to [1889.]", tease="Way before video games...", tag="BEFORE THEY WERE FAMOUS", size=130)


def s2(ctx, t, d):
    year(ctx, t, 1889, "KYOTO, JAPAN", "A small shop opens with one [product.]")


def s3(ctx, t, d):
    words_in(ctx, W_("[Playing] [cards.]"), LEFT, 540, 140, t, 0.0, stagger=0.1)
    cols = [RED, BLUE, (0.85, 0.5, 0.75), YELLOW, RED]
    for i, c in enumerate(cols):
        f = back_out(prog(t, 0.4 + i * 0.1, 0.45))
        ang = (i - 2) * 0.28 * f
        ctx.save()
        ctx.translate(CX, 1380)
        ctx.rotate(ang)
        playing_card(ctx, 0, -330, 1.5, 0, c, clamp(f * 3))
        ctx.restore()


def s4(ctx, t, d):
    words_in(ctx, W_("Then it tried taxis, instant rice, *reportedly* hotels..."), LEFT, 470, 84, t, 0.0, stagger=0.05)
    # three side businesses pop in and each gets a FLOP stamp
    old_car(ctx, 250, 1080 + drop_in(t, 0.3, 600), 0.45, YELLOW, t * 4)
    noodle_bowl(ctx, 540, 1080 + drop_in(t, 0.5, 600), 0.6, t)
    building(ctx, 850, 1110 + drop_in(t, 0.7, 600), 220, 300)
    for k, x in enumerate((250, 540, 850)):
        stamp(ctx, t, 1.3 + k * 0.18, "FLOP", x, 1000, size=70, rot=-0.25)
    if t > 2.2:
        words_in(ctx, W_("Then: [video] [games.]"), LEFT, 1400, 96, t, 2.2, stagger=0.08)
        gamepad(ctx, CX, 1260, 0.0 + 0.6 * pop(t, 2.4))


def s5(ctx, t, d):
    cta(ctx, t, "Favourite Nintendo [game?]", ["Mario Kart", "Zelda", "Pokémon", "Smash Bros"])


SCENES = list(zip(D, [s1, s2, s3, s4, s5]))
SHAKES = [(T[0] + 0.08, 0.7), (T[1] + 0.97, 1.0), (T[3] + 1.3, 0.6), (T[3] + 1.66, 0.8)]
SFX = ([(T[0], "boom"), (T[0] + 0.35, "pop"), (T[0] + 1.1, "pop")] + YEAR_SFX(T[1])
       + [(T[2], "boom")] + [(T[2] + 0.4 + i * 0.1, "pop") for i in range(5)]
       + [(T[3] + 0.3, "pop"), (T[3] + 0.5, "pop"), (T[3] + 0.7, "pop"), (T[3] + 1.3, "boom"), (T[3] + 1.48, "boom"), (T[3] + 1.66, "boom"), (T[3] + 2.4, "ding")]
       + CTA_SFX(T[4], 4))
