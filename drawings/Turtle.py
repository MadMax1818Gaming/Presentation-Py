import math
import turtle

# Set up the screen
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("#0b3d59")  # Deep ocean blue background
screen.title("Detailed Sea Turtle")
screen.tracer(0)  # Turn off animation for instant drawing

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def draw_polygon(points, fill_color, outline_color="#142b1d", pen_size=2):
    """Helper function to draw and fill any shape defined by (x, y) coordinates."""
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.pensize(pen_size)
    t.pencolor(outline_color)
    t.fillcolor(fill_color)
    t.begin_fill()
    for pt in points[1:]:
        t.goto(pt)
    t.goto(points[0])
    t.end_fill()


def draw_oval(cx, cy, rx, ry, fill_color, outline_color="#142b1d", pen_size=2, angle=0):
    """Helper function to draw a rotated oval."""
    t.penup()
    t.pensize(pen_size)
    t.pencolor(outline_color)
    t.fillcolor(fill_color)

    rad = math.radians(angle)
    cos_a = math.cos(rad)
    sin_a = math.sin(rad)

    steps = 60
    t.begin_fill()
    for i in range(steps + 1):
        theta = 2 * math.pi * i / steps
        x = rx * math.cos(theta)
        y = ry * math.sin(theta)
        # Rotate and translate
        rx_pos = cx + (x * cos_a - y * sin_a)
        ry_pos = cy + (x * sin_a + y * cos_a)
        if i == 0:
            t.goto(rx_pos, ry_pos)
            t.pendown()
        else:
            t.goto(rx_pos, ry_pos)
    t.end_fill()


def draw_water_ripples():
    """Draw subtle background ripples for depth."""
    t.pensize(2)
    ripples = [(-220, 240, 120), (200, -210, 150), (-180, -250, 90), (230, 190, 110)]
    for x, y, r in ripples:
        t.penup()
        t.goto(x, y - r)
        t.pencolor("#125275")
        t.pendown()
        t.circle(r)


def draw_tail():
    """Draw a small pointed tail at the bottom of the shell."""
    tail_pts = [(-12, -165), (0, -215), (12, -165)]
    draw_polygon(tail_pts, "#4c7c59", "#1d3824", 2)


def draw_flippers():
    """Draw front and back flippers with scale textures."""
    # Front Left Flipper
    fl_pts = [
        (-85, 85), (-160, 120), (-250, 145), (-295, 130),
        (-280, 95), (-210, 50), (-135, 25), (-95, 30)
    ]
    draw_polygon(fl_pts, "#4c7c59", "#1d3824", 3)

    # Front Right Flipper (mirrored)
    fr_pts = [(-x, y) for x, y in fl_pts]
    draw_polygon(fr_pts, "#4c7c59", "#1d3824", 3)

    # Back Left Flipper
    bl_pts = [
        (-65, -125), (-115, -170), (-145, -230), (-125, -245),
        (-85, -220), (-45, -160)
    ]
    draw_polygon(bl_pts, "#3e694a", "#1d3824", 3)

    # Back Right Flipper (mirrored)
    br_pts = [(-x, y) for x, y in bl_pts]
    draw_polygon(br_pts, "#3e694a", "#1d3824", 3)

    # Add scale spots along the flippers
    spots = [
        # Front left spots
        (-150, 95, 10, 6, -20), (-185, 108, 12, 7, -15), (-225, 118, 11, 6, -10),
        (-260, 120, 8, 5, -10), (-170, 75, 9, 5, -25), (-210, 85, 10, 5, -20),
        # Front right spots
        (150, 95, 10, 6, 20), (185, 108, 12, 7, 15), (225, 118, 11, 6, 10),
        (260, 120, 8, 5, 10), (170, 75, 9, 5, 25), (210, 85, 10, 5, 20),
        # Back flipper spots
        (-95, -175, 8, 5, 55), (-115, -205, 9, 5, 60),
        (95, -175, 8, 5, -55), (115, -205, 9, 5, -60),
    ]
    for sx, sy, r1, r2, ang in spots:
        draw_oval(sx, sy, r1, r2, "#2a4d34", "#1d3824", 1, ang)


def draw_head():
    """Draw the turtle's head, eyes, and head scales."""
    # Neck & Head base
    draw_oval(0, 195, 42, 58, "#588c66", "#1d3824", 3)

    # Head scale patterns (osteoderms)
    draw_oval(0, 215, 14, 20, "#386143", "#1d3824", 1)
    draw_oval(-18, 195, 10, 15, "#386143", "#1d3824", 1, 15)
    draw_oval(18, 195, 10, 15, "#386143", "#1d3824", 1, -15)
    draw_oval(-14, 168, 9, 12, "#386143", "#1d3824", 1, 10)
    draw_oval(14, 168, 9, 12, "#386143", "#1d3824", 1, -10)

    # Eyes
    for side in [-1, 1]:
        ex = side * 34
        ey = 212
        # Eye socket/white
        draw_oval(ex, ey, 8, 11, "#e8f0e6", "#142b1d", 2, side * -12)
        # Pupil
        draw_oval(ex + (side * 2), ey + 1, 4, 6, "#0d140f", "#0d140f", 1, side * -12)
        # Eye shine
        draw_oval(ex + (side * 1), ey + 4, 1.5, 1.5, "#ffffff", "#ffffff", 1)


def draw_shell():
    """Draw the layered carapace with marginal rim and central scutes."""
    # 1. Outer Marginal Rim (Dark border of the shell)
    draw_oval(0, -10, 138, 175, "#2b4228", "#121f10", 4)

    # 2. Inner Shell Base (Warm olive/amber tone)
    draw_oval(0, -10, 120, 155, "#6b8e4e", "#1d3018", 2)

    # 3. Marginal Rim Divider Lines (creates the outer ring of small plates)
    t.pencolor("#121f10")
    t.pensize(2)
    for i in range(18):
        angle = math.radians(i * (360 / 18))
        x1 = 120 * math.cos(angle)
        y1 = -10 + 155 * math.sin(angle)
        x2 = 138 * math.cos(angle)
        y2 = -10 + 175 * math.sin(angle)
        t.penup()
        t.goto(x1, y1)
        t.pendown()
        t.goto(x2, y2)

    # 4. Central Vertebral Scutes (5 hexagonal plates down the spine)
    central_y = [95, 42, -12, -65, -115]
    central_widths = [38, 48, 50, 45, 32]
    central_heights = [26, 28, 28, 26, 22]

    for y, w, h in zip(central_y, central_widths, central_heights):
        hex_pts = [
            (0, y + h),
            (w, y + h * 0.45),
            (w, y - h * 0.45),
            (0, y - h),
            (-w, y - h * 0.45),
            (-w, y + h * 0.45)
        ]
        # Outer scute plate
        draw_polygon(hex_pts, "#8ca856", "#233617", 3)

        # Inner highlight plate for 3D domed look
        inner_pts = [(px * 0.65, y + (py - y) * 0.65) for px, py in hex_pts]
        draw_polygon(inner_pts, "#a5bf6b", "#5c7534", 1)

    # 5. Lateral Costal Scutes (Side plates connecting central scutes to the rim)
    side_y_pairs = [(75, 25), (25, -30), (-30, -85), (-85, -125)]
    for idx, (y_top, y_bot) in enumerate(side_y_pairs):
        w_in = central_widths[idx]
        w_out = 112 if idx in [1, 2] else 95

        for side in [-1, 1]:
            costal_pts = [
                (side * w_in, y_top),
                (side * w_out, y_top - 10),
                (side * w_out, y_bot + 10),
                (side * w_in, y_bot)
            ]
            draw_polygon(costal_pts, "#769648", "#233617", 3)

            # Inner shading on side plates
            cx = sum(p[0] for p in costal_pts) / 4
            cy = sum(p[1] for p in costal_pts) / 4
            inner_costal = [
                (cx + (px - cx) * 0.6, cy + (py - cy) * 0.6)
                for px, py in costal_pts
            ]
            draw_polygon(inner_costal, "#8fae58", "#556e30", 1)


# Execute drawing layers in proper back-to-front order
draw_water_ripples()
draw_tail()
draw_flippers()
draw_head()
draw_shell()

# Update screen and keep window open
screen.update()
turtle.done()
