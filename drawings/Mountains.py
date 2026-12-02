import math
import turtle

WIDTH, HEIGHT = 1000, 800
screen = turtle.Screen()
screen.setup(width=WIDTH, height=HEIGHT)
screen.bgcolor("#121a2e")
screen.title("Detailed Alpine Forest & Mountain Landscape")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

_UNIT_CIRCLES = {
    s: [(math.cos(2 * math.pi * i / s), math.sin(2 * math.pi * i / s)) for i in range(s + 1)]
    for s in (12, 20, 32, 48, 64)
}


def lerp_color(c1, c2, factor):
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    return f"#{int(r1 + (r2 - r1) * factor):02x}{int(g1 + (g2 - g1) * factor):02x}{int(b1 + (b2 - b1) * factor):02x}"


def draw_poly(points, fill_color, outline_color=None, pen_size=1):
    t.penup()
    t.goto(points[0])
    if outline_color:
        t.pensize(pen_size)
        t.pencolor(outline_color)
        t.pendown()
    t.fillcolor(fill_color)
    t.begin_fill()
    for pt in points[1:]:
        t.goto(pt)
    t.goto(points[0])
    t.end_fill()


def draw_oval(cx, cy, rx, ry, fill_color, outline_color=None, pen_size=1, steps=32):
    unit_pts = _UNIT_CIRCLES.get(steps)
    if unit_pts is None:
        unit_pts = [(math.cos(2 * math.pi * i / steps), math.sin(2 * math.pi * i / steps)) for i in range(steps + 1)]
        _UNIT_CIRCLES[steps] = unit_pts
    t.penup()
    if outline_color:
        t.pensize(pen_size)
        t.pencolor(outline_color)
    t.fillcolor(fill_color)
    t.goto(cx + rx, cy)
    if outline_color:
        t.pendown()
    t.begin_fill()
    for ux, uy in unit_pts[1:]:
        t.goto(cx + rx * ux, cy + ry * uy)
    t.end_fill()


def draw_sky_and_celestials():
    hw, hh = WIDTH // 2, HEIGHT // 2
    bands = 48
    sky_top = 400
    sky_bot = -80
    bh = (sky_top - sky_bot) / bands
    for i in range(bands):
        f = i / (bands - 1)
        if f < 0.45:
            col = lerp_color("#142342", "#4b5d8a", f / 0.45)
        elif f < 0.78:
            col = lerp_color("#4b5d8a", "#c97a63", (f - 0.45) / 0.33)
        else:
            col = lerp_color("#c97a63", "#f5be7a", (f - 0.78) / 0.22)
        yt = sky_top - i * bh
        yb = yt - bh - 1
        draw_poly([(-hw, yt), (hw, yt), (hw, yb), (-hw, yb)], col)

    golden = math.pi * (3.0 - math.sqrt(5.0))
    for i in range(1, 55):
        ang = i * golden
        r = 52 * math.sqrt(i)
        sx = r * math.cos(ang)
        sy = 260 + r * math.sin(ang) * 0.42
        if abs(sx) < 485 and 120 < sy < 390:
            fade = (sy - 120) / 270
            sc = lerp_color("#808cb0", "#fff9e6", fade)
            draw_oval(sx, sy, 1.1 + (i % 3) * 0.5, 1.1 + (i % 3) * 0.5, sc, steps=12)

    sun_x, sun_y = 240, 85
    for g in range(16, 0, -1):
        gf = g / 16
        draw_oval(sun_x, sun_y, 48 + g * 14, 48 + g * 14, lerp_color("#ffdf9e", "#d4856a", gf), steps=48)
    draw_oval(sun_x, sun_y, 46, 46, "#fff5d6", steps=48)

    cloud_clusters = (
        (-340, 235, 1.15, "#8c6d87", "#e8a587"),
        (-110, 275, 0.90, "#76658a", "#dba08a"),
        (140, 250, 1.10, "#856a87", "#f2b885"),
        (360, 210, 0.95, "#947084", "#f7c78b"),
        (-240, 165, 0.80, "#a87782", "#f5b882"),
    )
    for cx, cy, sc, shadow_c, light_c in cloud_clusters:
        puffs = ((-55, -4, 48, 14), (-20, 6, 56, 18), (22, 4, 52, 16), (58, -5, 42, 12), (0, -6, 68, 13))
        for dx, dy, rx, ry in puffs:
            draw_oval(cx + dx * sc, cy + dy * sc - 3, rx * sc, ry * sc, shadow_c, steps=20)
        for dx, dy, rx, ry in puffs:
            draw_oval(cx + dx * sc, cy + dy * sc + 2, rx * sc * 0.94, ry * sc * 0.88, light_c, steps=20)


def draw_mountain_range(peaks, base_y, lit_col, dark_col, snow_lit, snow_dark, snow_line_ratio):
    n = len(peaks)
    poly_base = [(peaks[0][0], base_y)] + peaks + [(peaks[-1][0], base_y)]
    draw_poly(poly_base, dark_col)

    for i in range(1, n - 1, 2):
        lx, ly = peaks[i - 1]
        px, py = peaks[i]
        rx, ry = peaks[i + 1]

        ridge_x = px - (px - lx) * 0.14
        ridge_y = base_y + (py - base_y) * 0.12
        draw_poly([(px, py), (rx, ry), (rx, base_y), (ridge_x, ridge_y)], lit_col)

        spur_x = px + (rx - px) * 0.45
        spur_y = py - (py - ry) * 0.45
        draw_poly([(spur_x, spur_y), (rx, ry), (rx, base_y), (spur_x - 18, base_y)], lerp_color(lit_col, dark_col, 0.35))

        if snow_line_ratio > 0:
            sl_l = (px - (px - lx) * snow_line_ratio, py - (py - ly) * snow_line_ratio)
            sl_r = (px + (rx - px) * snow_line_ratio, py - (py - ry) * snow_line_ratio)
            mid_notch_1 = (px - (px - lx) * (snow_line_ratio * 0.55), py - (py - ly) * (snow_line_ratio * 0.72))
            mid_crest = (px - (px - lx) * 0.08, py - (py - base_y) * (snow_line_ratio * 0.42))
            mid_notch_2 = (px + (rx - px) * (snow_line_ratio * 0.52), py - (py - ry) * (snow_line_ratio * 0.68))

            draw_poly([(px, py), sl_l, mid_notch_1, mid_crest], snow_dark)
            draw_poly([(px, py), mid_crest, mid_notch_2, sl_r], snow_lit)


def draw_mist_band(y_center, height, color, wave_amp):
    hw = WIDTH // 2
    pts_top = []
    pts_bot = []
    for x in range(-hw, hw + 25, 25):
        w1 = math.sin(x * 0.012 + y_center * 0.05) * wave_amp + math.cos(x * 0.027) * (wave_amp * 0.4)
        pts_top.append((x, y_center + height * 0.5 + w1))
        pts_bot.append((x, y_center - height * 0.5 + w1 * 0.5))
    draw_poly(pts_top + list(reversed(pts_bot)), color)


def draw_pine_tree(x, y, h, dark_c, mid_c, light_c, trunk_c):
    w = h * 0.38
    tw = max(1.5, h * 0.045)
    draw_poly([(x - tw, y), (x + tw, y), (x + tw * 0.7, y + h * 0.25), (x - tw * 0.7, y + h * 0.25)], trunk_c)

    tiers = 6
    for tier in range(tiers):
        tf = tier / tiers
        ty_bot = y + h * (0.14 + tf * 0.72)
        ty_top = ty_bot + h * (0.28 - tf * 0.08)
        tier_w = w * (1.0 - tf * 0.76)

        draw_poly([(x, ty_top), (x - tier_w, ty_bot), (x, ty_bot + h * 0.03)], dark_c)
        draw_poly([(x, ty_top), (x + tier_w, ty_bot), (x, ty_bot + h * 0.03)], mid_c)
        draw_poly([(x, ty_top), (x + tier_w * 0.62, ty_bot + h * 0.01), (x + tier_w * 0.15, ty_bot + h * 0.035)], light_c)


def draw_forest_and_valley():
    hw = WIDTH // 2

    far_peaks = [
        (-520, 45), (-430, 195), (-350, 110), (-240, 265), (-145, 135),
        (-30, 295), (85, 145), (195, 250), (295, 130), (410, 230), (520, 75)
    ]
    draw_mountain_range(far_peaks, -60, "#756a94", "#4c4973", "#ffe6cf", "#b6b1d4", 0.44)
    draw_mist_band(35, 55, "#9c829e", 10)

    mid_peaks = [
        (-520, 10), (-400, 165), (-295, 65), (-165, 225), (-55, 85),
        (75, 210), (185, 70), (315, 195), (425, 80), (520, 145)
    ]
    draw_mountain_range(mid_peaks, -100, "#52537a", "#313659", "#f7d4b2", "#8e93bd", 0.36)
    draw_mist_band(-25, 48, "#727399", 8)

    ridge_pts = [(-hw, -130)]
    for x in range(-hw, hw + 20, 20):
        ry = -35 + math.sin(x * 0.008 + 0.6) * 26 + math.cos(x * 0.021) * 11
        ridge_pts.append((x, ry))
    ridge_pts.append((hw, -130))
    draw_poly(ridge_pts, "#213847")

    for i in range(68):
        tx = -495 + i * 14.8 + math.sin(i * 2.1) * 4
        ty = -48 + math.sin(tx * 0.008 + 0.6) * 24 + (i % 3) * 4
        th = 34 + (i * 7 % 18)
        draw_pine_tree(tx, ty, th, "#162936", "#223d4d", "#335769", "#121d24")

    draw_mist_band(-62, 42, "#4b697d", 7)

    lake_top = -82
    lake_bot = -235
    l_bands = 24
    lbh = (lake_top - lake_bot) / l_bands
    for i in range(l_bands):
        f = i / (l_bands - 1)
        col = lerp_color("#5e7b94", "#1b3347", f)
        yt = lake_top - i * lbh
        yb = yt - lbh - 1
        draw_poly([(-hw, yt), (hw, yt), (hw, yb), (-hw, yb)], col)

    for r in range(22):
        rf = r / 21
        ry = lake_top - 6 - rf * (lake_top - lake_bot - 14)
        rw = 18 + rf * 75 + math.sin(r * 1.9) * 14
        rx_shift = 240 - rf * 35 + math.cos(r * 2.3) * 12
        rc = lerp_color("#ffdca8", "#6d899e", rf * 0.7)
        draw_oval(rx_shift, ry, rw, 1.4 + rf * 1.2, rc, steps=20)

    mid_slope_pts = [(-hw, -260)]
    for x in range(-hw, hw + 20, 20):
        sy = -125 - (x * 0.04) + math.sin(x * 0.009 - 0.8) * 22 + math.cos(x * 0.025) * 8
        mid_slope_pts.append((x, sy))
    mid_slope_pts.append((hw, -260))
    draw_poly(mid_slope_pts, "#182e36")

    for i in range(52):
        tx = -490 + i * 19.2 + math.cos(i * 1.7) * 5
        ty = -142 - (tx * 0.04) + math.sin(tx * 0.009 - 0.8) * 20 - (i % 4) * 5
        th = 58 + (i * 11 % 28)
        draw_pine_tree(tx, ty, th, "#0f2129", "#1b3842", "#2e5963", "#14181c")

    draw_mist_band(-188, 36, "#375563", 6)

    fg_left = [(-hw, -400), (-hw, -175), (-360, -210), (-210, -245), (-65, -275), (80, -310), (hw, -335), (hw, -400)]
    draw_poly(fg_left, "#0f1f24")

    fg_right = [(hw, -400), (hw, -205), (370, -235), (220, -268), (50, -305), (-140, -345), (-hw, -365), (-hw, -400)]
    draw_poly(fg_right, "#0b171c")

    for b in range(18):
        bx = -470 + b * 55 + math.sin(b * 2.4) * 15
        by = -255 - abs(bx) * 0.14 + (b % 3) * 12
        brx = 26 + (b % 4) * 9
        bry = 14 + (b % 3) * 5
        draw_oval(bx, by, brx, bry, "#122429", steps=20)
        draw_oval(bx + 3, by + 3, brx * 0.82, bry * 0.75, "#1d383d", steps=20)

    fg_trees = (
        (-465, -360, 245), (-405, -385, 290), (-340, -355, 210), (-285, -395, 260),
        (-220, -370, 185), (-165, -405, 220), (-105, -390, 165),
        (135, -400, 175), (195, -385, 215), (260, -405, 265), (325, -370, 230),
        (385, -395, 295), (455, -375, 270),
    )
    for tx, ty, th in fg_trees:
        draw_pine_tree(tx, ty, th, "#081214", "#12262b", "#24484f", "#171412")

    for f in range(42):
        fx = -480 + f * 23.5 + math.sin(f * 3.1) * 6
        fy = -395 + (f % 4) * 7
        fh = 16 + (f % 5) * 4
        draw_poly([(fx - 2, fy), (fx + 2, fy), (fx + math.sin(f) * 5, fy + fh)], "#1a3638")
        if f % 4 == 0:
            fc = "#f2b866" if f % 8 == 0 else "#e07a6c"
            draw_oval(fx + math.sin(f) * 5, fy + fh, 2.5, 2.5, fc, steps=12)


draw_sky_and_celestials()
draw_forest_and_valley()

screen.update()
turtle.done()
