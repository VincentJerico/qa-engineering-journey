import math, os, random, re

from feather_lib import feather

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIGHT, DARK = "1f2328", "e6edf3"
random.seed(41)


def currentcolor(svg):
    return svg.replace("#" + LIGHT, "currentColor")


def sun_svg(ink):
    rays = []
    for i in range(36):
        a = i * 2 * math.pi / 36 + random.uniform(-0.02, 0.02)
        ln = random.uniform(22, 44)
        r0 = 40.0
        px, py = -math.sin(a), math.cos(a)
        x0, y0 = math.cos(a) * r0, math.sin(a) * r0
        x1, y1 = math.cos(a) * (r0 + ln), math.sin(a) * (r0 + ln)
        m1x = math.cos(a) * (r0 + ln / 3) + px * random.uniform(-3, 3)
        m1y = math.sin(a) * (r0 + ln / 3) + py * random.uniform(-3, 3)
        m2x = math.cos(a) * (r0 + 2 * ln / 3) + px * random.uniform(-3, 3)
        m2y = math.sin(a) * (r0 + 2 * ln / 3) + py * random.uniform(-3, 3)
        rays.append('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x0, y0, m1x, m1y, m2x, m2y, x1, y1))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="-100 -100 200 200">'
        '<g fill="none" stroke="#%s" stroke-linecap="round">'
        '<g stroke-width="1.1"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="120s" repeatCount="indefinite"/>%s</g>'
        '<circle r="34" stroke-width="1.4"/>'
        '<circle r="34" cx="0.7" cy="0.5" stroke-width="0.7" opacity="0.6"/>'
        "</g></svg>"
    ) % (ink, "".join(rays))


def feather_svg(ink):
    return feather(ink, 6, 7, "-1")


def sprites_svg():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg">'
        '<symbol id="feather" viewBox="-30 -10 60 150">%s</symbol>'
        '<symbol id="sun" viewBox="-100 -100 200 200">%s</symbol>'
        "</svg>"
    ) % (currentcolor(feather_svg(LIGHT)), currentcolor(re.search(r"<svg[^>]*>(.*)</svg>", sun_svg(LIGHT), re.S).group(1)))


def band_svg(ink):
    spots = [(60, 40, -25, 0.55, 0.5), (250, 70, 20, 0.7, 0.75), (450, 30, -40, 0.6, 0.6),
             (650, 75, 30, 0.8, 0.9), (830, 45, -15, 0.65, 0.7)]
    body = "".join('<g transform="translate(%d,%d) rotate(%d) scale(%.2f)" opacity="%.2f">%s</g>'
                   % (x, y, r, s, op, feather(ink, 6, 7, "-%d" % (i + 1)))
                   for i, (x, y, r, s, op) in enumerate(spots))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="140" viewBox="0 0 900 140">%s</svg>' % body


def badge(label, ink):
    w = 20 + round(len(label) * 7.2)
    return w, ('<g><rect x="1" y="1" width="%d" height="26" rx="6" fill="none" stroke="#%s" stroke-width="1.5"/>'
               '<text x="10" y="18.5" font-family="Menlo, Consolas, monospace" font-size="12" fill="#%s">%s</text></g>'
               % (w - 2, ink, ink, label))


def badges_svg(ink):
    labels = ["91 manual cases", "108 automated tests", "9 areas done", "2 bug reports"]
    parts, x, total = [], 0, 0
    for label in labels:
        w, g = badge(label, ink)
        parts.append('<g transform="translate(%d,0)">%s</g>' % (x, g))
        x += w + 12
        total = x - 12
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="28" viewBox="0 0 %d 28">%s</svg>' % (total, total, "".join(parts))


for ink, tag in ((LIGHT, "light"), (DARK, "dark")):
    for path, data in (("assets/readme-feathers-%s.svg" % tag, band_svg(ink)),
                       ("assets/readme-badges-%s.svg" % tag, badges_svg(ink))):
        with open(os.path.join(REPO, path), "w") as f:
            f.write(data)

with open(os.path.join(REPO, "docs/assets/sprites.svg"), "w") as f:
    f.write(sprites_svg())
with open(os.path.join(REPO, "docs/assets/feather.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" width="60" height="150" viewBox="-30 -10 60 150">%s</svg>' % feather_svg(LIGHT))
print("done", sorted(os.listdir(os.path.join(REPO, "docs/assets"))))