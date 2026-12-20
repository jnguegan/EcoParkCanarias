"""Generates the illustrated Canary Islands artwork (hero + placeholders), logo and icons.

Run via build.py. All artwork is original and procedurally drawn: a volcanic
island landscape with the peak, the Atlantic and terraced fruit orchards.
"""
import math
import random

GOLD = "#E2A93B"
DEEP = "#1C3340"


def _ridge(rng, y, amp, step, w=1600, h=900, jag=0.0):
    pts = [f"M-40,{h} L-40,{y}"]
    x = -40
    while x < w + 40:
        s = rng.uniform(step * .6, step * 1.4)
        x2 = x + s
        y2 = y + rng.uniform(-amp, amp)
        c = y + rng.uniform(-amp * 1.2, amp * .4) - jag
        pts.append(f"Q{x + s / 2:.1f},{c:.1f} {x2:.1f},{y2:.1f}")
        x = x2
    pts.append(f"L{w + 40},{h} Z")
    return " ".join(pts)


def landscape_svg(seed=11):
    rng = random.Random(seed)
    w, h = 1600, 900
    px, py = 1010, 250          # summit of the peak
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMax slice">',
         '<defs>',
         '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fc3d3"/><stop offset=".45" stop-color="#e9dcc0"/><stop offset=".7" stop-color="#f6d9a2"/><stop offset="1" stop-color="#f1c98a"/></linearGradient>',
         '<radialGradient id="sun" cx=".76" cy=".2" r=".5"><stop offset="0" stop-color="#fff3d2" stop-opacity="1"/><stop offset=".25" stop-color="#ffd98c" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98c" stop-opacity="0"/></radialGradient>',
         '<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f9fb4"/><stop offset="1" stop-color="#2f6680"/></linearGradient>',
         '<linearGradient id="peak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9b7f74"/><stop offset="1" stop-color="#b79e8c"/></linearGradient>',
         '<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8f1e2" stop-opacity="0"/><stop offset=".6" stop-color="#f8f1e2" stop-opacity=".55"/><stop offset="1" stop-color="#f8f1e2" stop-opacity="0"/></linearGradient>',
         '</defs>',
         f'<rect width="{w}" height="{h}" fill="url(#sky)"/>',
         f'<rect width="{w}" height="{h}" fill="url(#sun)"/>',
         '<circle cx="1216" cy="180" r="34" fill="#fff1c9" opacity=".9"/>']
    # thin clouds (the sea of clouds below the summit)
    for i in range(5):
        cx, cy = rng.uniform(100, 1500), rng.uniform(120, 260)
        o.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rng.uniform(90, 200):.0f}" ry="{rng.uniform(6, 12):.0f}" fill="#fffaf0" opacity=".55"/>')
    # the Atlantic
    o.append(f'<rect x="0" y="540" width="{w}" height="360" fill="url(#sea)"/>')
    for i in range(14):
        y = 552 + i * 9 + rng.uniform(-2, 2)
        x = rng.uniform(0, 700)
        o.append(f'<path d="M{x:.0f},{y:.0f} h{rng.uniform(40, 160):.0f}" stroke="#d7ecf2" stroke-width="1.4" opacity=".35"/>')
    # the volcano: broad shield with a steep summit cone
    left, right, base = 380, 1640, 600
    peak = (f"M{left},{base} C{left + 200},{base - 60} {px - 420},{py + 190} {px - 300},{py + 150} "
            f"C{px - 270},{py + 132} {px - 230},{py + 128} {px - 200},{py + 140} "     # Pico Viejo shoulder
            f"C{px - 160},{py + 132} {px - 110},{py + 90} {px - 80},{py + 50} "
            f"C{px - 50},{py + 14} {px - 26},{py} {px},{py} C{px + 30},{py} {px + 60},{py + 24} {px + 110},{py + 80} "
            f"C{px + 300},{py + 200} {right - 260},{base - 70} {right},{base} Z")
    o.append(f'<path d="{peak}" fill="url(#peak)"/>')
    # winter snow on the summit
    o.append(f'<path d="M{px - 62},{py + 40} C{px - 40},{py + 16} {px - 20},{py} {px},{py} C{px + 22},{py} {px + 46},{py + 18} {px + 70},{py + 44} '
             f'L{px + 46},{py + 38} L{px + 30},{py + 54} L{px + 10},{py + 36} L{px - 12},{py + 56} L{px - 30},{py + 38} Z" fill="#f6efe4" opacity=".92"/>')
    # lava streaks on the cone
    for s in (-1, 1):
        o.append(f'<path d="M{px + s * 20},{py + 60} Q{px + s * 70},{py + 170} {px + s * 160},{py + 290}" stroke="#866a60" stroke-width="10" fill="none" opacity=".35" stroke-linecap="round"/>')
    o.append(f'<rect x="0" y="440" width="{w}" height="140" fill="url(#haze)"/>')
    # volcanic hills, far to near
    for y, amp, step, col in ((600, 16, 220, "#8a6553"), (660, 22, 200, "#70503f"), (730, 18, 260, "#583d2f")):
        o.append(f'<path d="{_ridge(rng, y, amp, step)}" fill="{col}"/>')
    # terraced orchard on the near hill
    o.append(f'<path d="{_ridge(rng, 770, 14, 300)}" fill="#47321f"/>')
    tree_cols = ("#3f6b33", "#4e7a3a", "#35592b", "#5c8a43")
    for r in range(4):
        ty = 790 + r * 30
        o.append(f'<path d="M-40,{ty + 10} Q800,{ty - 14} 1640,{ty + 10}" stroke="#2f2118" stroke-width="3" fill="none" opacity=".55"/>')
        x = rng.uniform(-20, 30)
        while x < w + 40:
            rr = 11 + r * 3 + rng.uniform(-2, 3)
            yy = ty - rr * .55 + (abs(x - 800) / 800) ** 2 * 10
            c = rng.choice(tree_cols)
            o.append(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{rr:.0f}" fill="{c}"/>'
                     f'<circle cx="{x - rr * .3:.0f}" cy="{yy - rr * .35:.0f}" r="{rr * .45:.0f}" fill="#7fae57" opacity=".45"/>')
            if rng.random() < .25:
                o.append(f'<circle cx="{x + rr * .35:.0f}" cy="{yy + rr * .1:.0f}" r="{max(2, rr * .14):.0f}" fill="{GOLD}" opacity=".9"/>')
            x += rr * 2 + rng.uniform(10, 34)
    o.append(f'<rect x="0" y="880" width="{w}" height="20" fill="#2a1d14"/>')
    o.append('</svg>')
    return "".join(o)


def _inner(svg):
    return svg[svg.index(">") + 1:svg.rindex("</svg>")]


def logo_emblem_svg():
    """EcoPark Canarias emblem: a round window onto the volcano, the Atlantic and
    the orchard terraces, inside a sun-gold ring on deep ocean blue."""
    inner = _inner(landscape_svg())
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
            '<defs><clipPath id="win"><circle cx="200" cy="200" r="160"/></clipPath></defs>'
            f'<circle cx="200" cy="200" r="196" fill="{DEEP}"/>'
            f'<circle cx="200" cy="200" r="184" fill="none" stroke="{GOLD}" stroke-width="5"/>'
            '<g clip-path="url(#win)">'
            f'<svg x="40" y="40" width="320" height="320" viewBox="680 110 720 720" preserveAspectRatio="xMidYMid slice">{inner}</svg></g>'
            f'<circle cx="200" cy="200" r="160" fill="none" stroke="#F8F4EA" stroke-width="3" opacity=".9"/></svg>')


def emblem(color=GOLD, size=None, cls="emblem"):
    return f'<img class="{cls}" src="/assets/logo-emblem.png" alt="" width="64" height="64">'


def favicon_svg():
    """Simplified emblem for browser tabs: volcano, sun and sea (sharp at 16px)."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
            f'<circle cx="200" cy="200" r="200" fill="{DEEP}"/>'
            f'<circle cx="200" cy="200" r="182" fill="none" stroke="{GOLD}" stroke-width="16"/>'
            f'<circle cx="262" cy="132" r="34" fill="{GOLD}"/>'
            '<path d="M70,272 L170,128 Q200,108 230,128 L330,272 Z" fill="#D9B98C"/>'
            '<path d="M150,156 L170,128 Q200,108 230,128 L250,156 L228,148 L212,166 L196,146 L178,164 Z" fill="#F8F4EA"/>'
            '<path d="M58,272 H342 V300 Q200,330 58,300 Z" fill="#6FA3B8"/>'
            '<path d="M86,316 Q200,346 314,316" stroke="#7FAE57" stroke-width="20" fill="none" stroke-linecap="round"/></svg>')


ICONS = {
    "leaf": "M5 19c0-8.3 6-14 14-14 0 8.3-6 14-14 14zM5 19l8-8",
    "tree": "M12 22v-7M8 22h8M12 3C8 3 5 5.8 5 9.2 5 12.6 8 15 12 15s7-2.4 7-5.8C19 5.8 16 3 12 3z",
    "cabin": "M3 11l9-6 9 6M5 10v6h14v-6M10 16v-3h4v3M6 16v5M18 16v5M12 16v5",
    "heart": "M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z",
    "family": "M8 8a2.5 2.5 0 100-5 2.5 2.5 0 000 5zM16 9a2 2 0 100-4 2 2 0 000 4zM3.5 20v-4.5C3.5 12.5 5.5 11 8 11s4.5 1.5 4.5 4.5V20M12.5 20v-3.5c0-2.3 1.6-3.5 3.5-3.5s3.5 1.2 3.5 3.5V20",
    "star": "M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z",
    "terrace": "M3 13h18M5 13v8M19 13v8M3 9h18M7 9V5M17 9V5M11 9V3",
    "walkway": "M2 10c5 3 15 3 20 0M2 10v4M22 10v4M7 12v6M12 12.5v6M17 12v6M2 14c5 3 15 3 20 0",
    "dining": "M7 3v8M5 3v4a2 2 0 004 0V3M7 11v10M16 3c-2 1.5-2 6 0 8v10M16 11c1.5 0 2-2.5 2-4.5S17.5 3 16 3",
    "spa": "M12 20c-5 0-9-3-9-7 3 0 6 1.2 9 4.2 3-3 6-4.2 9-4.2 0 4-4 7-9 7zM12 17c-2.2-3-2.2-7.5 0-11 2.2 3.5 2.2 8 0 11z",
    "compass": "M12 21a9 9 0 100-18 9 9 0 000 18zM15.5 8.5l-2 5-5 2 2-5z",
    "fish": "M3 12c3-4 6.5-6 10-6 4 0 7 3 8.5 6-1.5 3-4.5 6-8.5 6-3.5 0-7-2-10-6zM3 12l-1-4M3 12l-1 4M16.5 11h.01",
    "bird": "M4 14c2 0 4-1 5.5-4C11 7 13 6 15.5 6 18 6 20 8 20 10l2 .5-2 1c-.5 4-4 7.5-9 7.5-3 0-5.5-1.5-7-5zM16 9h.01M10 13l-3 5",
    "binoculars": "M6 19a3.5 3.5 0 100-7 3.5 3.5 0 000 7zM18 19a3.5 3.5 0 100-7 3.5 3.5 0 000 7zM9.5 15h5M4 12.5L6 5h3l1 7M20 12.5L18 5h-3l-1 7",
    "camera": "M3 8h4l2-3h6l2 3h4v11H3zM12 17a4 4 0 100-8 4 4 0 000 8z",
    "book": "M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5zM4 20.5A2.5 2.5 0 006.5 23H20v-5",
    "microscope": "M6 21h12M9 21c-3-1-4-4-3-7M10 3h4v8h-4zM12 11v3M8 14h8M14 7h3",
    "people": "M9 11a3.5 3.5 0 100-7 3.5 3.5 0 000 7zM2.5 21c0-4 3-6.5 6.5-6.5s6.5 2.5 6.5 6.5M16 4.3a3.5 3.5 0 010 6.4M18 14.8c2 .8 3.5 2.8 3.5 6.2",
    "paw": "M12 20c-3 0-5-1.6-5-3.5S9.5 12 12 12s5 2.6 5 4.5-2 3.5-5 3.5zM6 11a1.8 1.8 0 100-3.6A1.8 1.8 0 006 11zM18 11a1.8 1.8 0 100-3.6 1.8 1.8 0 000 3.6zM9.5 7.5a1.8 1.8 0 100-3.6 1.8 1.8 0 000 3.6zM14.5 7.5a1.8 1.8 0 100-3.6 1.8 1.8 0 000 3.6z",
    "monkey": "M12 20a6 6 0 100-12 6 6 0 000 12zM6 12.5a2 2 0 110-4M18 12.5a2 2 0 100-4M9.5 13.5h.01M14.5 13.5h.01M10 17c1.2.8 2.8.8 4 0",
    "turtle": "M4 14c0-4 3.6-7 8-7s8 3 8 7zM20 13l2-1M6 14l-1 3M18 14l1 3M9 7.5L12 14l3-6.5",
    "frog": "M4 16c0-4 3.6-6 8-6s8 2 8 6c0 2-2 3-4 3H8c-2 0-4-1-4-3zM7.5 10a2.5 2.5 0 115 0M11.5 10a2.5 2.5 0 115 0M9 15c2 1 4 1 6 0",
    "butterfly": "M12 7v12M12 10C9 5 3 4 3 8.5c0 3 3 4.5 6 4C5.5 14 5 19 8.5 19c2 0 3.5-3 3.5-6M12 10c3-5 9-6 9-1.5 0 3-3 4.5-6 4 3.5 1.5 4 6.5.5 6.5-2 0-3.5-3-3.5-6",
    "drop": "M12 21a6 6 0 006-6c0-4.5-6-12-6-12S6 10.5 6 15a6 6 0 006 6z",
    "shield": "M12 21s7-3 7-10V5l-7-2-7 2v6c0 7 7 10 7 10zM9 12l2 2 4-4",
    "globe": "M12 21a9 9 0 100-18 9 9 0 000 18zM3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z",
    "rain": "M7 15a4 4 0 01-.5-8A5.5 5.5 0 0117 6a4 4 0 01.5 9zM8 18l-1 3M12 18l-1 3M16 18l-1 3",
    "river": "M2 8c3 0 3-2 6-2s3 2 6 2 3-2 6-2M2 13c3 0 3-2 6-2s3 2 6 2 3-2 6-2M2 18c3 0 3-2 6-2s3 2 6 2 3-2 6-2",
    "sun": "M12 16a4 4 0 100-8 4 4 0 000 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4",
    "map": "M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14",
    "hand": "M7 11l3.5-3.5a2 2 0 012.8 0L14 8l2.5-2.5M2 13l5-5 3 1M22 13l-5-5-3.5 3.5a2 2 0 01-2.8-2.8M5 15l3 3M8 13l4 4M11 12l3 3M2 13l7 7 2-1M22 13l-6 6",
    "school": "M2 9l10-5 10 5-10 5zM6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5M22 9v6",
    "ball": "M12 21a9 9 0 100-18 9 9 0 000 18zM12 7l4 3-1.5 4.5h-5L8 10zM12 3v4M16 10l4.5-1.5M14.5 14.5l2.5 4M9.5 14.5L7 18.5M8 10L3.5 8.5",
    "seed": "M12 21v-8M12 13c0-4 3-7 7-7 0 4-3 7-7 7zM12 15c0-3-2.4-5.5-6-5.5 0 3 2.4 5.5 6 5.5z",
    "tools": "M14.7 6.3a4 4 0 015 5L18 13l-7-7 1.7-1.7a4 4 0 012 2zM11 6L3 14v4h4l8-8M8 17l-2-2",
    "mail": "M3 6h18v12H3zM3 7l9 6 9-6",
    "arrow": "M5 12h14M13 6l6 6-6 6",
    "search": "M11 18a7 7 0 100-14 7 7 0 000 14zM20 20l-4-4",
    "check": "M5 12.5l4.5 4.5L19 7.5",
    "alert": "M12 3l10 18H2zM12 10v5M12 18h.01",
    "fruit": "M12 7c-4.4 0-7 3.4-7 7.2C5 18 8 21 12 21s7-3 7-6.8C19 10.4 16.4 7 12 7zM12 7c0-2 1-3.5 3-4M12 7c-1.5-1.7-3.5-2.2-5.5-1.5 1 1.8 3 2.4 5.5 1.5",
    "avocado": "M12 3c-2.6 0-4 2.6-4.6 6C6.5 11 5 12.8 5 15.5 5 19 8 21.5 12 21.5s7-2.5 7-6c0-2.7-1.5-4.5-2.4-6.5C16 5.6 14.6 3 12 3zM12 18a2.6 2.6 0 100-5.2 2.6 2.6 0 000 5.2z",
    "bee": "M12 9a4 4 0 014 4v2a4 4 0 01-8 0v-2a4 4 0 014-4zM8.3 13h7.4M8.3 16h7.4M10 9.5L8 6M14 9.5L16 6M8.5 11C6 8 3 8.5 3 10.5S6.5 13 8.5 12M15.5 11C18 8 21 8.5 21 10.5S17.5 13 15.5 12",
    "mountain": "M2 20l7-12 3.5 5 2.5-3.5L22 20zM7.6 10.4L9 12l1.4-1.6",
    "wave": "M2 12c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 17c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M12 7V3M9 5l3-2 3 2",
    "island": "M3 18c3-1.5 6-2 9-2s6 .5 9 2M7 16.5l4-7 2 3 1.5-2 3.5 6.5",
    "pen": "M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4",
}


def icon(name, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<path d="{ICONS[name]}"/></svg>')
