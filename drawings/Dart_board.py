import math
import turtle

screen = turtle.Screen()
screen.setup(850, 850)
screen.bgcolor("#141414")
screen.title("Realistic Dartboard")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

SECTORS = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]

R_BOARD = 370
R_NUM_RING = 322
R_DOUBLE_OUT = 275
R_DOUBLE_IN = 256
R_TREBLE_OUT = 172
R_TREBLE_IN = 153
R_OUTER_BULL = 27
R_INNER_BULL = 12

C_BLACK_SISAL = "#1B1B1B"
C_CREAM_SISAL = "#EADBC8"
C_RED = "#C8232C"
C_GREEN = "#1E7B46"
C_WIRE_BASE = "#7A8288"
C_WIRE_HIGHLIGHT = "#D5DCE0"


def polar_to_cart(r, angle_deg):
    rad = math.radians(angle_deg)
    return r * math.cos(rad), r * math.sin(rad)


def draw_filled_circle(r, fill_col, border_col="", pen_size=1):
    t.penup()
    t.goto(0, -r)
    t.setheading(0)
    t.pencolor(border_col if border_col != "" else fill_col)
    t.fillcolor(fill_col)
    t.pensize(pen_size)
    t.pendown()
    t.begin_fill()
    t.circle(r)
    t.end_fill()


def draw_annular_sector(r_in, r_out, start_deg, end_deg, fill_col):
    t.penup()
    t.pencolor(fill_col)
    t.fillcolor(fill_col)
    t.pensize(1)

    x0, y0 = polar_to_cart(r_in, start_deg)
    t.goto(x0, y0)
    t.pendown()
    t.begin_fill()

    steps = 10
    for i in range(steps + 1):
        ang = start_deg + (end_deg - start_deg) * (i / steps)
        px, py = polar_to_cart(r_in, ang)
        t.goto(px, py)

    for i in range(steps, -1, -1):
        ang = start_deg + (end_deg - start_deg) * (i / steps)
        px, py = polar_to_cart(r_out, ang)
        t.goto(px, py)

    t.goto(x0, y0)
    t.end_fill()


def draw_wire_circle(r):
    t.penup()
    t.goto(0, -r)
    t.setheading(0)
    t.pencolor(C_WIRE_BASE)
    t.pensize(3)
    t.pendown()
    t.circle(r)

    t.penup()
    t.goto(-0.8, -r + 0.8)
    t.setheading(0)
    t.pencolor(C_WIRE_HIGHLIGHT)
    t.pensize(1)
    t.pendown()
    t.circle(r)


def draw_wire_spoke(r_in, r_out, angle_deg):
    x1, y1 = polar_to_cart(r_in, angle_deg)
    x2, y2 = polar_to_cart(r_out, angle_deg)

    t.penup()
    t.goto(x1, y1)
    t.pencolor(C_WIRE_BASE)
    t.pensize(2.5)
    t.pendown()
    t.goto(x2, y2)

    t.penup()
    t.goto(x1 - 0.6, y1 + 0.6)
    t.pencolor(C_WIRE_HIGHLIGHT)
    t.pensize(1)
    t.pendown()
    t.goto(x2 - 0.6, y2 + 0.6)


def draw_digit(digit, cx, cy, scale, col):
    # 7-segment coordinates normalized to [-0.5, 0.5] x [-1, 1]
    segs = {
        "a": ((-0.45, 0.95), (0.45, 0.95)),
        "b": ((0.5, 0.85), (0.5, 0.05)),
        "c": ((0.5, -0.05), (0.5, -0.85)),
        "d": ((-0.45, -0.95), (0.45, -0.95)),
        "e": ((-0.5, -0.05), (-0.5, -0.85)),
        "f": ((-0.5, 0.85), (-0.5, 0.05)),
        "g": ((-0.45, 0.0), (0.45, 0.0)),
    }
    digit_map = {
        0: ("a", "b", "c", "d", "e", "f"),
        1: ("b", "c"),
        2: ("a", "b", "g", "e", "d"),
        3: ("a", "b", "g", "c", "d"),
        4: ("f", "g", "b", "c"),
        5: ("a", "f", "g", "c", "d"),
        6: ("a", "f", "e", "d", "c", "g"),
        7: ("a", "b", "c"),
        8: ("a", "b", "c", "d", "e", "f", "g"),
        9: ("a", "b", "c", "d", "f", "g"),
    }
    t.pencolor(col)
    t.pensize(2.4)
    for seg_key in digit_map[digit]:
        p1, p2 = segs[seg_key]
        t.penup()
        t.goto(cx + p1[0] * scale, cy + p1[1] * scale)
        t.pendown()
        t.goto(cx + p2[0] * scale, cy + p2[1] * scale)


def draw_wire_number(num, cx, cy):
    scale = 12.0
    if num < 10:
        draw_digit(num, cx + 1.2, cy - 1.2, scale, "#000000")
        draw_digit(num, cx, cy, scale, "#E6ECEF")
    else:
        tens = num // 10
        ones = num % 10
        offset = 8.5
        draw_digit(tens, cx - offset + 1.2, cy - 1.2, scale, "#000000")
        draw_digit(ones, cx + offset + 1.2, cy - 1.2, scale, "#000000")
        draw_digit(tens, cx - offset, cy, scale, "#E6ECEF")
        draw_digit(ones, cx + offset, cy, scale, "#E6ECEF")


def draw_dartboard():
    draw_filled_circle(R_BOARD + 8, "#0A0A0A")
    draw_filled_circle(R_BOARD, C_BLACK_SISAL, "#333333", 2)

    for i in range(20):
        center_angle = 90 - (i * 18)
        start_angle = center_angle - 9
        end_angle = center_angle + 9

        is_even = i % 2 == 0
        single_col = C_BLACK_SISAL if is_even else C_CREAM_SISAL
        ring_col = C_RED if is_even else C_GREEN

        draw_annular_sector(
            R_OUTER_BULL, R_TREBLE_IN, start_angle, end_angle, single_col
        )
        draw_annular_sector(
            R_TREBLE_IN, R_TREBLE_OUT, start_angle, end_angle, ring_col
        )
        draw_annular_sector(
            R_TREBLE_OUT, R_DOUBLE_IN, start_angle, end_angle, single_col
        )
        draw_annular_sector(
            R_DOUBLE_IN, R_DOUBLE_OUT, start_angle, end_angle, ring_col
        )

    # Deterministic sisal fiber grain speckles
    for k in range(450):
        r = R_OUTER_BULL + 4 + ((k * 73) % (R_DOUBLE_OUT - R_OUTER_BULL - 8))
        theta = (k * 137.508) % 360
        gx, gy = polar_to_cart(r, theta)
        t.penup()
        t.goto(gx, gy)
        t.dot(1.6, "#8C7D6B" if k % 2 == 0 else "#2E2E2E")

    for i in range(20):
        spoke_angle = 90 - (i * 18) + 9
        draw_wire_spoke(R_OUTER_BULL, R_DOUBLE_OUT, spoke_angle)

    for radius in (
        R_DOUBLE_OUT,
        R_DOUBLE_IN,
        R_TREBLE_OUT,
        R_TREBLE_IN,
        R_NUM_RING,
    ):
        draw_wire_circle(radius)

    draw_filled_circle(R_OUTER_BULL, C_GREEN)
    draw_wire_circle(R_OUTER_BULL)
    draw_filled_circle(R_INNER_BULL, C_RED)
    draw_wire_circle(R_INNER_BULL)

    for i, num in enumerate(SECTORS):
        angle = 90 - (i * 18)
        nx, ny = polar_to_cart(R_NUM_RING, angle)
        draw_wire_number(num, nx, ny)


draw_dartboard()
screen.update()
turtle.done()
