import math
import turtle

# Screen setup
WIDTH, HEIGHT = 900, 900
screen = turtle.Screen()
screen.setup(width=WIDTH, height=HEIGHT)
screen.bgcolor("#041c2c")
screen.title("Hyper-Detailed Hawksbill Sea Turtle")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# Pre-compute unit circle coordinates for common step counts
_UNIT_CIRCLES = {
    s: [(math.cos(2 * math.pi * i / s), math.sin(2 * math.pi * i / s)) for i in range(s + 1)]
    for s in (10, 12, 14, 16, 18, 20, 22, 24, 36, 48, 64)
}


def lerp_color(c1, c2, factor):
    """Smoothly blend two hex colors together (factor 0.0 to 1.0)."""
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    return f"#{int(r1 + (r2 - r1) * factor):02x}{int(g1 + (g2 - g1) * factor):02x}{int(b1 + (b2 - b1) * factor):02x}"


def draw_poly(points, fill_color, outline_color=None, pen_size=1):
    """Optimized polygon drawer."""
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


def draw_oval(cx, cy, rx, ry, fill_color, outline_color=None, pen_size=1, angle=0, steps=24):
    """Optimized rotated oval using pre-computed trig tables."""
    unit_pts = _UNIT_CIRCLES.get(steps)
    if unit_pts is None:
        unit_pts = [(math.cos(2 * math.pi * i / steps), math.sin(2 * math.pi * i / steps)) for i in range(steps + 1)]
        _UNIT_CIRCLES[steps] = unit_pts

    t.penup()
    if outline_color:
        t.pensize(pen_size)
        t.pencolor(outline_color)
    t.fillcolor(fill_color)

    if angle == 0:
        t.goto(cx + rx, cy)
        if outline_color:
            t.pendown()
        t.begin_fill()
        for ux, uy in unit_pts[1:]:
            t.goto(cx + rx * ux, cy + ry * uy)
        t.end_fill()
    else:
        rad = math.radians(angle)
        cos_a, sin_a = math.cos(rad), math.sin(rad)
        t.goto(cx + rx * cos_a, cy + rx * sin_a)
        if outline_color:
            t.pendown()
        t.begin_fill()
        for ux, uy in unit_pts[1:]:
            x, y = rx * ux, ry * uy
            t.goto(cx + (x * cos_a - y * sin_a), cy + (x * sin_a + y * cos_a))
        t.end_fill()


def draw_ocean_environment():
    """Draw smooth ocean depth gradient, soft sunbeams, water caustics, and spiral bubbles."""
    half_w, half_h = WIDTH // 2, HEIGHT // 2

    # 1. Smooth 40-band vertical ocean gradient (sunlit turquoise top -> abyssal navy bottom)
    bands = 40
    band_h = HEIGHT / bands
    for i in range(bands):
        factor = i / (bands - 1)
        col = lerp_color("#167aa3", "#031624", factor ** 0.85)
        y_top = half_h - i * band_h
        y_bot = y_top - band_h - 1
        draw_poly([(-half_w, y_top), (half_w, y_top), (half_w, y_bot), (-half_w, y_bot)], col)

    # 2. Soft, feathered underwater sunbeams (layered overlapping shafts)
    beam_configs = [
        (-420, -180, -140, 260, "#1985b0", "#11668c"),
        (-220, -30, 80, 420, "#1c8eb8", "#126b91"),
        (-60, 90, 280, 450, "#177ea6", "#0f5e82"),
        (-450, -320, -320, -80, "#15759c", "#0e587a"),
    ]
    for top_l, top_r, bot_l, bot_r, outer_c, inner_c in beam_configs:
        draw_poly([(top_l, half_h), (top_r, half_h), (bot_r, -half_h), (bot_l, -half_h)], outer_c)
        inset_t = (top_r - top_l) * 0.25
        inset_b = (bot_r - bot_l) * 0.25
        draw_poly(
            [(top_l + inset_t, half_h), (top_r - inset_t, half_h),
             (bot_r - inset_b, -half_h), (bot_l + inset_b, -half_h)],
            inner_c
        )

    # 3. Shimmering underwater caustic light-net curves in the upper water column
    t.pencolor("#2aa3cf")
    for row in range(6):
        y_base = 420 - row * 65
        t.pensize(max(1, 3 - row // 2))
        t.penup()
        for x in range(-half_w, half_w + 20, 20):
            wave = math.sin(x * 0.015 + row * 1.3) * 18 + math.cos(x * 0.032 - row) * 8
            t.goto(x, y_base + wave)
            if x == -half_w:
                t.pendown()

    # 4. Deterministic Golden-Angle Spiral Bubbles (framing the turtle naturally)
    golden_angle = math.pi * (3.0 - math.sqrt(5.0))
    for i in range(12, 56):
        theta = i * golden_angle
        radius = 65 * math.sqrt(i)
        bx = radius * math.cos(theta)
        by = radius * math.sin(theta)

        if abs(bx) > 420 or abs(by) > 420:
            continue

        depth_factor = (by + half_h) / HEIGHT
        br = 2.0 + (i % 4) * 0.7 + depth_factor * 3.0
        bubble_fill = lerp_color("#0e4a69", "#3cb6e3", depth_factor)
        bubble_rim = lerp_color("#1c6d94", "#9be4ff", depth_factor)

        draw_oval(bx, by, br, br, bubble_fill, bubble_rim, 1, steps=16)
        if br > 3.2:
            draw_oval(bx - br * 0.32, by + br * 0.32, br * 0.28, br * 0.28, "#e3f8ff", steps=10)


def get_flipper_points(side=1):
    """Return smooth curved coordinates for front and rear flippers."""
    front = [
        (side * 85, 95), (side * 155, 135), (side * 245, 165),
        (side * 325, 160), (side * 355, 138), (side * 335, 105),
        (side * 270, 65), (side * 190, 32), (side * 115, 22), (side * 88, 40)
    ]
    back = [
        (side * 65, -135), (side * 120, -180), (side * 165, -255),
        (side * 150, -280), (side * 115, -270), (side * 75, -225),
        (side * 42, -165)
    ]
    return front, back


def draw_drop_shadow():
    """Draw a soft underwater shadow offset beneath the turtle."""
    ox, oy = 18, -24
    shadow_col = "#031522"
    for side in (-1, 1):
        fl, bl = get_flipper_points(side)
        draw_poly([(x + ox, y + oy) for x, y in fl], shadow_col)
        draw_poly([(x + ox, y + oy) for x, y in bl], shadow_col)
    draw_oval(ox, 215 + oy, 46, 65, shadow_col, steps=36)
    draw_oval(ox, -10 + oy, 152, 195, shadow_col, steps=48)


def draw_detailed_flippers():
    """Draw shaded flippers with claws and multi-tone scale mosaics."""
    leading_scales = (
        (130, 118, 16, 9, -22), (168, 134, 18, 10, -18),
        (208, 148, 18, 10, -14), (248, 155, 16, 9, -8),
        (286, 154, 14, 8, -2), (320, 145, 12, 7, 12),
    )
    mid_scales = (
        (145, 92, 13, 8, -25), (182, 106, 14, 8, -20),
        (220, 118, 14, 8, -16), (258, 124, 12, 7, -12),
        (292, 122, 10, 6, -5), (165, 68, 11, 7, -28),
        (202, 80, 12, 7, -22), (240, 88, 11, 6, -18),
    )
    back_scales = (
        (85, -165, 11, 7, 50), (108, -195, 12, 7, 55),
        (130, -228, 11, 7, 60), (142, -255, 9, 6, 65),
        (72, -195, 9, 6, 52), (95, -225, 10, 6, 58),
        (115, -250, 8, 5, 62),
    )

    for side in (-1, 1):
        front, back = get_flipper_points(side)

        # Keratin flipper claws
        draw_poly([(side * 235, 162), (side * 248, 178), (side * 258, 163)], "#d9cfa3", "#2b2616", 1)
        draw_poly([(side * 285, 163), (side * 298, 176), (side * 305, 161)], "#d9cfa3", "#2b2616", 1)

        # Base flipper shapes & inner contour shading
        draw_poly(back, "#2c4a34", "#122116", 3)
        draw_poly(front, "#3b6145", "#122116", 3)
        draw_poly([(x * 0.92 + side * 8, y * 0.92 + 5) for x, y in front], "#4d7a58")

        for sx, sy, rx, ry, ang in leading_scales:
            draw_oval(side * sx, sy, rx, ry, "#243d2b", "#101f14", 1.5, side * ang, steps=20)
            draw_oval(side * (sx - 2), sy + 2, rx * 0.55, ry * 0.5, "#3c6347", steps=14)

        for sx, sy, rx, ry, ang in mid_scales:
            draw_oval(side * sx, sy, rx, ry, "#294731", "#132418", 1, side * ang, steps=18)

        for i in range(14):
            tf = i / 13
            draw_oval(side * (120 + tf * 195), 32 + tf * 72, 6, 4, "#233b29", "#132418", 1, side * -20, steps=12)

        for sx, sy, rx, ry, ang in back_scales:
            draw_oval(side * sx, sy, rx, ry, "#1f3625", "#0f1c12", 1, side * ang, steps=16)


def draw_detailed_head_and_tail():
    """Draw tail and sculpted head with hawk-like beak, nostrils, scales, and multi-layered eyes."""
    draw_poly([(-14, -175), (0, -235), (14, -175)], "#33543c", "#122116", 2.5)
    for ty in (-188, -202, -215):
        draw_oval(0, ty, 4, 5, "#1f3625", "#122116", 1, steps=12)

    # Neck & head layered shading
    draw_oval(0, 195, 44, 62, "#395e43", "#122116", 3, steps=36)
    draw_oval(0, 198, 37, 54, "#4b7857", steps=36)
    draw_oval(0, 204, 28, 42, "#5b8f69", steps=36)

    # Hawksbill beak & nostrils
    draw_poly([(-14, 248), (0, 266), (14, 248), (8, 238), (-8, 238)], "#8f855c", "#1f1d12", 2)
    draw_oval(-5, 247, 1.8, 3, "#142117", steps=10)
    draw_oval(5, 247, 1.8, 3, "#142117", steps=10)

    head_plates = (
        (0, 226, 10, 13, 0), (0, 198, 13, 16, 0), (0, 168, 12, 14, 0),
        (-13, 232, 7, 10, 15), (13, 232, 7, 10, -15),
        (-21, 210, 9, 13, 18), (21, 210, 9, 13, -18),
        (-22, 182, 10, 13, 12), (22, 182, 10, 13, -12),
        (-18, 156, 9, 11, 8), (18, 156, 9, 11, -8),
        (-28, 155, 6, 8, 15), (28, 155, 6, 8, -15),
        (-10, 145, 7, 7, 0), (10, 145, 7, 7, 0),
    )
    for hx, hy, rx, ry, ang in head_plates:
        draw_oval(hx, hy, rx, ry, "#27422e", "#112115", 1.5, ang, steps=20)
        draw_oval(hx, hy + 1, rx * 0.6, ry * 0.6, "#3b6145", steps=14)

    # Multi-layered eyes
    for side in (-1, 1):
        ex, ey, ang = side * 35, 214, side * -14
        draw_oval(ex + side, ey, 10, 14, "#243d2b", "#101c13", 1.5, ang, steps=22)
        draw_oval(ex + side * 2, ey, 7.5, 11, "#c79c38", "#101c13", 1.5, ang, steps=22)
        draw_oval(ex + side * 3, ey + 0.5, 4.5, 7, "#090f0b", steps=18)
        draw_oval(ex + side * 1.5, ey + 4, 2, 2.5, "#ffffff", steps=10)
        draw_oval(ex + side * 3.5, ey - 3, 1, 1, "#d4f1ff", steps=10)


def draw_marbled_scute(points, center, base_col, amber_col, dark_col, highlight_col):
    """Draw a single shell scute with tortoiseshell radial streaks and 3D bevel."""
    draw_poly(points, base_col, "#1a1107", 3)

    cx, cy = center
    n = len(points)

    for i in range(n):
        p1, p2 = points[i], points[(i + 1) % n]
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        for step in range(5):
            t1, t2 = step * 0.2, (step + 1) * 0.2
            e1x, e1y = p1[0] + dx * t1, p1[1] + dy * t1
            e2x, e2y = p1[0] + dx * t2, p1[1] + dy * t2
            e1_in = (cx + (e1x - cx) * 0.90, cy + (e1y - cy) * 0.90)
            e2_in = (cx + (e2x - cx) * 0.90, cy + (e2y - cy) * 0.90)
            draw_poly([(cx, cy), e1_in, e2_in], amber_col if (i + step) % 2 == 0 else dark_col)

    mid_ring = [(cx + (px - cx) * 0.55, cy + (py - cy) * 0.55) for px, py in points]
    draw_poly(mid_ring, lerp_color(base_col, amber_col, 0.5))

    top_dome = [(cx + (px - cx) * 0.28, cy + (py - cy) * 0.28) for px, py in points]
    draw_poly(top_dome, highlight_col)

    # Crisp dark outline on top for sharp plate separation
    t.penup()
    t.goto(points[0])
    t.pensize(3)
    t.pencolor("#170f06")
    t.pendown()
    for pt in points[1:]:
        t.goto(pt)
    t.goto(points[0])


def draw_detailed_shell():
    """Draw the complete carapace with 24 marginal plates, 8 costal scutes, and 5 vertebral scutes."""
    draw_oval(0, -10, 148, 188, "#1c1308", "#0d0803", 4, steps=64)
    draw_oval(0, -10, 142, 180, "#4a3214", steps=64)

    num_marginals = 24
    for i in range(num_marginals):
        a1 = math.radians(i * (360 / num_marginals) - 90)
        a2 = math.radians((i + 1) * (360 / num_marginals) - 90)
        c1, s1 = math.cos(a1), math.sin(a1)
        c2, s2 = math.cos(a2), math.sin(a2)

        marg_poly = [
            (120 * c1, -10 + 155 * s1),
            (120 * c2, -10 + 155 * s2),
            (145 * c2, -10 + 184 * s2),
            (145 * c1, -10 + 184 * s1),
        ]
        draw_poly(marg_poly, "#734b1d" if i % 2 == 0 else "#573713", "#170f06", 2)

        mx = sum(p[0] for p in marg_poly) * 0.25
        my = sum(p[1] for p in marg_poly) * 0.25
        draw_oval(mx, my, 4, 4, "#b87d32", steps=10)

    draw_oval(0, -10, 122, 157, "#2e1e0b", "#170f06", 3, steps=64)

    v_y = (104, 48, -10, -68, -122)
    v_w = (36, 48, 50, 44, 30)
    v_h = (30, 30, 30, 28, 25)

    costal_rows = (
        (128, 76, 36, 48, 86, 114),
        (76, 18, 48, 50, 114, 121),
        (18, -40, 50, 44, 121, 114),
        (-40, -102, 44, 30, 114, 84),
    )

    for y_top, y_bot, w_in_top, w_in_bot, w_out_top, w_out_bot in costal_rows:
        for side in (-1, 1):
            c_pts = [
                (side * w_in_top, y_top),
                (side * w_out_top, y_top - 8),
                (side * w_out_bot, y_bot + 8),
                (side * w_in_bot, y_bot),
            ]
            cx = side * ((w_in_top + w_in_bot) * 0.5 + 18)
            cy = (y_top + y_bot) * 0.5 + 4
            draw_marbled_scute(c_pts, (cx, cy), "#7d511c", "#c9882c", "#331e08", "#e0a443")

    for idx, (y, w, h) in enumerate(zip(v_y, v_w, v_h)):
        w_top = (v_w[idx - 1] if idx > 0 else w) * 0.65
        w_bot = (v_w[idx + 1] if idx < len(v_y) - 1 else w) * 0.65

        hex_pts = [
            (0, y + h), (w_top, y + h * 0.55), (w, y), (w_bot, y - h * 0.55),
            (0, y - h), (-w_bot, y - h * 0.55), (-w, y), (-w_top, y + h * 0.55),
        ]
        draw_marbled_scute(hex_pts, (0, y + 3), "#8c5b20", "#d99634", "#3b230a", "#f0b554")

    # Central Dorsal Keel Ridge
    t.penup()
    t.goto(0, 128)
    t.pensize(3)
    t.pencolor("#f7ca79")
    t.pendown()
    t.goto(0, -142)


# Render Scene Back-to-Front
draw_ocean_environment()
draw_drop_shadow()
draw_detailed_head_and_tail()
draw_detailed_flippers()
draw_detailed_shell()

screen.update()
turtle.done()
