"""Animated Reel renderer for Success Behind It (1080x1920, 30 fps), v2: punchier motion + sound effects.

Usage: python3 reel.py <spec.py> <out_dir> [--stills t1,t2,...]
A spec defines SCENES = [(seconds, draw_fn), ...], optional SFX = [(global_time, kind), ...],
optional SHAKES = [(global_time, strength), ...] and OUT_NAME.
Draw functions get (ctx, t, d): t = seconds into the scene, d = scene length.
"""
import math, os, random, subprocess, sys, importlib.util, wave
import numpy as np
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
BG = (0x0E / 255, 0x0E / 255, 0x10 / 255)
INK = (0xF5 / 255, 0xF5 / 255, 0xF0 / 255)
LIME = (0xC6 / 255, 0xF4 / 255, 0x32 / 255)
HL = "HL"  # marker: word gets a lime highlighter swipe behind it
MUTED = (0.55, 0.55, 0.53)
HEAD = "Space Grotesk"
BODY = "Inter"
SAFE_TOP, SAFE_BOTTOM = 250, 1480
LEFT = 96
WIPE = 0.16  # seconds for the lime wipe between scenes


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = clamp(x)
    return x ** 3


def ease_in_out(x):
    x = clamp(x)
    return 3 * x * x - 2 * x * x * x


def back_out(x, s=2.2):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1


def elastic_out(x):
    x = clamp(x)
    if x in (0, 1):
        return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * (2 * math.pi) / 3) + 1


def prog(t, start, dur):
    return clamp((t - start) / dur)


# ---------- background ----------
_rng = random.Random(7)
PARTICLES = [(_rng.random() * W, _rng.random() * H, 2 + _rng.random() * 4, 20 + _rng.random() * 60, _rng.random()) for _ in range(38)]


def background(ctx, t=0):
    ctx.set_source_rgb(*BG)
    ctx.paint()
    g = cairo.RadialGradient(W * 0.8 + 90 * math.sin(t * 0.9), 420 + 60 * math.cos(t * 0.7), 0, W * 0.8, 420, 1000)
    g.add_color_stop_rgba(0, *LIME, 0.13)
    g.add_color_stop_rgba(1, *LIME, 0.0)
    ctx.set_source(g)
    ctx.paint()
    # drifting dot grid
    off = (t * 24) % 90
    ctx.set_source_rgba(*INK, 0.05)
    for gx in range(0, W + 90, 90):
        for gy in range(-90, H + 90, 90):
            ctx.rectangle(gx - 2, gy + off - 2, 4, 4)
    ctx.fill()
    # rising particles
    for x, y, r, sp, ph in PARTICLES:
        yy = (y - t * sp) % H
        a = 0.25 + 0.25 * math.sin(t * 2 + ph * 6)
        ctx.set_source_rgba(*LIME, a * 0.6)
        ctx.arc(x + 14 * math.sin(t + ph * 6), yy, r, 0, 2 * math.pi)
        ctx.fill()


# ---------- text ----------
def font(ctx, family, size, bold=True):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s):
    return ctx.text_extents(s)[4]


def header(ctx, alpha=1.0):
    font(ctx, HEAD, 34)
    ctx.set_source_rgba(*INK, alpha)
    ctx.move_to(LEFT, SAFE_TOP + 10)
    ctx.show_text("SUCCESS BEHIND IT")
    ctx.set_source_rgba(*LIME, alpha)
    ctx.arc(W - LEFT - 10, SAFE_TOP - 1, 10, 0, 2 * math.pi)
    ctx.fill()


def progress_bar(ctx, frac):
    y = SAFE_TOP + 44
    ctx.set_source_rgba(*INK, 0.12)
    ctx.rectangle(LEFT, y, W - 2 * LEFT, 6)
    ctx.fill()
    ctx.set_source_rgb(*LIME)
    ctx.rectangle(LEFT, y, (W - 2 * LEFT) * clamp(frac), 6)
    ctx.fill()


def rounded(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def pill(ctx, label, x, y, alpha=1.0, size=30, scale=1.0):
    font(ctx, HEAD, size)
    w = text_w(ctx, label)
    ph, pw = size * 1.9, w + size * 1.4
    if scale <= 0.01 or alpha <= 0:
        return pw
    ctx.save()
    ctx.translate(x + pw / 2, y + ph / 2)
    ctx.scale(scale, scale)
    ctx.translate(-pw / 2, -ph / 2)
    rounded(ctx, 0, 0, pw, ph, ph / 2)
    ctx.set_source_rgba(*LIME, alpha)
    ctx.fill()
    ctx.set_source_rgba(*BG, alpha)
    ctx.move_to(size * 0.7, ph / 2 + size * 0.36)
    ctx.show_text(label)
    ctx.restore()
    return pw


def W_(s):
    """Words in *stars* are lime; words in [brackets] get the lime highlighter."""
    out = []
    for w in s.split():
        if w.startswith("[") or w.endswith("]"):
            out.append((w.strip("[]"), HL))
        elif w.startswith("*") or w.endswith("*"):
            out.append((w.strip("*"), LIME))
        else:
            out.append((w, INK))
    return out


def wrap(ctx, words, max_w):
    lines, cur = [], []
    for wd in words:
        test = " ".join(w for w, _ in cur + [wd])
        if cur and text_w(ctx, test) > max_w:
            lines.append(cur)
            cur = [wd]
        else:
            cur.append(wd)
    if cur:
        lines.append(cur)
    return lines


def words_in(ctx, spec, x, y, size, t, start, stagger=0.06, family=HEAD, max_w=W - 2 * LEFT,
             line_h=1.14, bold=True, style="slam", out_at=None):
    """Kinetic text. style: 'slam' (drops in big, bounces to size) or 'rise' (slides up)."""
    font(ctx, family, size, bold)
    # Measure with no zoom applied, so line breaks never flip between frames while the camera moves
    m = ctx.get_matrix()
    ctx.identity_matrix()
    lines = wrap(ctx, spec, max_w - 8)
    space = text_w(ctx, "a b") - text_w(ctx, "ab")
    widths = {w: text_w(ctx, w) for line in lines for w, _ in line}
    ctx.set_matrix(m)
    out = 1.0 if out_at is None else 1 - ease_in(prog(t, out_at, 0.2))
    i, yy = 0, y
    for line in lines:
        xx = x
        for w, col in line:
            ws = start + i * stagger
            p = prog(t, ws, 0.32)
            ww = widths[w]
            if p <= 0:
                xx += ww + space
                i += 1
                continue
            a = clamp(p * 3) * out
            ctx.save()
            cx, cy = xx + ww / 2, yy - size * 0.35
            if style == "slam":
                s = 1 + (1 - back_out(p)) * 0.8
                ctx.translate(cx, cy)
                ctx.rotate((1 - ease_out(p)) * (0.18 if i % 2 else -0.18))
                ctx.scale(s, s)
                ctx.translate(-cx, -cy)
            else:
                ctx.translate(0, (1 - back_out(p)) * size * 0.7)
            if col == HL:
                hp = ease_out(prog(t, ws + 0.12, 0.22))
                pad = size * 0.12
                ctx.set_source_rgba(*LIME, out)
                rounded(ctx, xx - pad, yy - size * 0.82, (ww + 2 * pad) * hp, size * 1.02, 10)
                ctx.fill()
                tc = BG if hp > 0.55 else INK
                ctx.set_source_rgba(*tc, a)
            else:
                ctx.set_source_rgba(*col, a)
            ctx.move_to(xx, yy)
            ctx.show_text(w)
            ctx.restore()
            xx += ww + space
            i += 1
        yy += size * line_h
    return yy


# ---------- sound effects (synthesised, so they're free to use) ----------
SR = 44100


def _env(n, attack=0.005, decay=None):
    t = np.arange(n) / SR
    a = np.clip(t / attack, 0, 1)
    d = np.exp(-t / (decay or (n / SR / 4)))
    return a * d


def sfx(kind):
    rng = np.random.default_rng(len(kind))
    if kind == "whoosh":
        n = int(0.34 * SR)
        noise = rng.standard_normal(n)
        t = np.arange(n) / SR
        # sweep a simple resonant filter by mixing differently smoothed noise
        out = np.zeros(n)
        y1 = 0.0
        for i in range(n):
            f = 0.02 + 0.25 * math.sin(math.pi * t[i] / 0.34)
            y1 += f * (noise[i] - y1)
            out[i] = y1
        env = np.sin(np.pi * np.clip(t / 0.34, 0, 1)) ** 2
        return out * env * 1.4
    if kind == "pop":
        n = int(0.09 * SR)
        t = np.arange(n) / SR
        f = 700 * np.exp(-t * 18) + 380
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.03) * 0.7
    if kind == "tick":
        n = int(0.025 * SR)
        t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * t) * 0.5 + rng.standard_normal(n) * 0.3) * _env(n, 0.001, 0.006) * 0.5
    if kind == "boom":
        n = int(0.6 * SR)
        t = np.arange(n) / SR
        f = 110 * np.exp(-t * 6) + 45
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.003, 0.18)
        click = rng.standard_normal(n) * _env(n, 0.001, 0.01) * 0.4
        return (body + click) * 0.95
    if kind == "buzz":
        n = int(0.7 * SR)
        t = np.arange(n) / SR
        gate = ((t % 0.35) < 0.24).astype(float)
        tone = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.25 + np.sin(2 * np.pi * 300 * t) * 0.2
        return tone * gate * 0.6
    if kind == "ding":
        n = int(1.0 * SR)
        t = np.arange(n) / SR
        s = np.sin(2 * np.pi * 1320 * t) + 0.5 * np.sin(2 * np.pi * 1980 * t) + 0.25 * np.sin(2 * np.pi * 2640 * t)
        return s * _env(n, 0.002, 0.25) * 0.35
    if kind == "scrub":
        n = int(0.8 * SR)
        t = np.arange(n) / SR
        noise = rng.standard_normal(n)
        sm = np.convolve(noise, np.ones(12) / 12, mode="same")
        strokes = 0.5 + 0.5 * np.sin(2 * np.pi * 5 * t)
        return sm * strokes * np.sin(np.pi * t / 0.8) * 1.6
    if kind == "squish":
        n = int(0.16 * SR)
        t = np.arange(n) / SR
        f = 180 + 260 * np.exp(-t * 25)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.004, 0.05) * 0.8
    if kind == "riser":
        n = int(0.9 * SR)
        t = np.arange(n) / SR
        f = 200 + 900 * (t / 0.9) ** 2
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / 0.9) ** 2 * 0.25
    raise ValueError(kind)


def build_audio(path, total, events):
    n = int(total * SR) + SR
    mix = np.zeros(n)
    for at, kind in events:
        s = sfx(kind)
        i = int(at * SR)
        if i < 0 or i >= n:
            continue
        j = min(n, i + len(s))
        mix[i:j] += s[: j - i]
    mix = mix[: int(total * SR)]
    peak = np.max(np.abs(mix)) or 1
    mix = mix / peak * 0.7
    data = (np.stack([mix, mix], axis=1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


# ---------- frame assembly ----------
def load_spec(path):
    spec = importlib.util.spec_from_file_location("spec", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def scene_at(scenes, tg):
    t0 = 0.0
    for k, (d, fn) in enumerate(scenes):
        if tg < t0 + d or k == len(scenes) - 1:
            return k, tg - t0, d, fn
        t0 += d


def shake_offset(shakes, tg):
    dx = dy = rot = 0.0
    for at, s in shakes:
        e = tg - at
        if 0 <= e < 0.45:
            k = s * math.exp(-e * 9)
            dx += k * 26 * math.sin(e * 95)
            dy += k * 20 * math.cos(e * 83)
            rot += k * 0.012 * math.sin(e * 70)
    return dx, dy, rot


def draw_frame(m, tg, ctx):
    scenes = m.SCENES
    total = sum(d for d, _ in scenes)
    k, t, d, fn = scene_at(scenes, tg)
    background(ctx, tg)
    ctx.save()
    # slow push-in on every scene, plus impact shakes
    z = 1 + 0.045 * ease_in_out(t / d)
    dx, dy, rot = shake_offset(getattr(m, "SHAKES", []), tg)
    ctx.translate(W / 2 + dx, H * 0.45 + dy)
    ctx.rotate(rot)
    ctx.scale(z, z)
    ctx.translate(-W / 2, -H * 0.45)
    fn(ctx, t, d)
    ctx.restore()
    header(ctx)
    progress_bar(ctx, tg / total)
    # lime wipe: sweeps up to cover the cut, then off the top
    if k < len(scenes) - 1 and t > d - WIPE:
        p = ease_in(prog(t, d - WIPE, WIPE))
        ctx.set_source_rgb(*LIME)
        ctx.rectangle(0, H * (1 - p), W, H * p + 2)
        ctx.fill()
    if k > 0 and t < WIPE:
        p = ease_out(prog(t, 0, WIPE))
        ctx.set_source_rgb(*LIME)
        ctx.rectangle(0, -2, W, H * (1 - p) + 2)
        ctx.fill()


def render(spec_path, out_dir, stills=None):
    m = load_spec(spec_path)
    scenes = m.SCENES
    total = sum(d for d, _ in scenes)
    os.makedirs(out_dir, exist_ok=True)
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surface)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    fo = cairo.FontOptions()
    fo.set_hint_metrics(cairo.HINT_METRICS_OFF)
    fo.set_hint_style(cairo.HINT_STYLE_NONE)
    ctx.set_font_options(fo)

    if stills:
        for s in stills:
            draw_frame(m, s, ctx)
            surface.write_to_png(os.path.join(out_dir, f"still_{s:05.2f}.png"))
        return

    slow = getattr(m, "SLOW", 1.0)  # 1.15 = everything 15% slower
    parts, t0 = [], 0.0
    for k, (d, fn) in enumerate(scenes):
        n = round(d * slow * FPS)
        tmp = os.path.join(out_dir, f"scene{k}.tmp.mp4")
        final = os.path.join(out_dir, f"scene{k}.mp4")
        p = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
             "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for f in range(n):
            draw_frame(m, t0 + f / FPS / slow, ctx)
            surface.flush()
            p.stdin.write(bytes(surface.get_data()))
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit(f"ffmpeg failed on scene {k}")
        os.replace(tmp, final)
        parts.append(final)
        t0 += d

    lst = os.path.join(out_dir, "list.txt")
    with open(lst, "w") as fh:
        fh.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
    joined = os.path.join(out_dir, "joined.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined], check=True)

    # sound: a whoosh on every wipe, plus the spec's own hits
    events = list(getattr(m, "SFX", []))
    acc = 0.0
    for d, _ in scenes[:-1]:
        acc += d
        events.append((acc - WIPE - 0.12, "whoosh"))
    events = [(at * slow, kind) for at, kind in events]
    wav = os.path.join(out_dir, "sfx.wav")
    build_audio(wav, total * slow, events)

    out = os.path.join(out_dir, getattr(m, "OUT_NAME", "reel.mp4"))
    tmp = out[:-4] + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", joined, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-bsf:v", "h264_metadata=sample_aspect_ratio=1/1",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    print(out)


if __name__ == "__main__":
    stills = None
    if "--stills" in sys.argv:
        stills = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
    render(sys.argv[1], sys.argv[2], stills)
