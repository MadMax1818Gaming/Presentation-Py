import math
import turtle

# --- Screen Setup ---
screen = turtle.Screen()
screen.setup(width=850, height=850)
screen.bgcolor("#141414")
screen.title("Realistic Dartboard - Turtle & Math")
screen.tracer(0)  # Turn off animation for instant rendering

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# --- Proportions & Colors ---
# Standard dartboard sector order starting from top (90 deg) going clockwise
SECTORS = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]

# Radii in pixels (scaled proportionally to official tournament dimensions)
R_BOARD = 360  # Outer black sisal backboard
R_NUM_RING = 315  # Wire number ring
R_DOUBLE_OUT = 270  # Outer edge of Double ring
R_DOUBLE_IN = 252  # Inner edge of Double ring
R_TREBLE_OUT = 168  # Outer edge of Treble ring
R_TREBLE_IN = 150  # Inner edge of Treble ring
R_OUTER_BULL = 26  # Outer bullseye (25)
R_INNER_BULL = 11  # Inner bullseye (50)

# Realistic Palette (Sisal textures & metallic wire)
C_BLACK_SISAL = "#1B1B1B"
C_CREAM_SISAL = "#EADBC8"
C_RED = "#C8232C"
C_GREEN = "#1E7B46"
C_WIRE_BASE = "#7A8288"
C_WIRE_HIGHLIGHT = "#D5DCE0"


def polar_to_cart(r, angle_deg):
    """Convert polar coordinates (radius, degrees) to Cartesian (x, y)."""
    rad = math.radians(angle_deg)
    return r * math.cos(rad), r * math.sin(rad)


def draw_filled_circle(r, fill_color, border_color=None, pen_size=1):
    """Draw a centered circle."""
    t.penup()
    t.goto(0, -r)
    t.setheading(0)
    t.color(border_color if border_color else fill_color, fill_color)
    t.pensize(pen_size)
    t.pendown()
    t.begin_fill()
    t.circle(r, steps=180)
    t.end_fill()


def draw_annular_sector(r_in, r_out, start_deg, end_deg, fill_color):
    """Draw a curved wedge (annular sector) using trigonometry."""
    t.penup()
    t.color(fill_color, fill_color)
    t.pensize(1)

    # Move to inner arc start
    x0, y0 = polar_to_cart(r_in, start_deg)
    t.goto(x0, y0)
    t.pendown()
    t.begin_fill()

    # Trace inner arc
    steps = 12
    for i in range(steps + 1):
        ang = start_deg + (end_deg - start_deg) * (i / steps)
        t.goto(polar_to_cart(r_in, ang))

    # Trace outer arc backwards
    for i in range(steps, -1, -1):
        ang = start_deg + (end_deg - start_deg) * (i / steps)
        t.goto(polar_to_cart(r_out, ang))

    t.goto(x0, y0)
    t.end_fill()


def draw_wire_circle(r):
    """Draw a metallic wire ring with subtle 3D highlight."""
    # Base shadow wire
    t.penup()
    t.goto(0, -r)
    t.setheading(0)
    t.color(C_WIRE_BASE)
    t.pensize(3)
    t.pendown()
    t.circle(r, steps=180)

    # Specular highlight offset slightly up-left
    t.penup()
    t.goto(-0.8, -r + 0.8)
    t.setheading(0)
    t.color(C_WIRE_HIGHLIGHT)
    t.pensize(1)
    t.pendown()
    t.circle(r, steps=180)


def draw_wire_spoke(r_in, r_out, angle_deg):
    """Draw a radial metallic divider wire."""
    x1, y1 = polar_to_cart(r_in, angle_deg)
    x2, y2 = polar_to_cart(r_out, angle_deg)

    # Base metallic line
    t.penup()
    t.goto(x1, y1)
    t.color(C_WIRE_BASE)
    t.pensize(2.5)
    t.pendown()
    t.goto(x2, y2)

    # Thin highlight line
    t.penup()
    t.goto(x1 - 0.6, y1 + 0.6)
    t.color(C_WIRE_HIGHLIGHT)
    t.pensize(1)
    t.pendown()
    t.goto(x2 - 0.6, y2 + 0.6)


def draw_dartboard():
    # 1. Outer cabinet / board shadow & sisal backing
    draw_filled_circle(R_BOARD + 8, "#0A0A0A")
    draw_filled_circle(R_BOARD, C_BLACK_SISAL, "#333333", 2)

    # 2. Draw all 20 sectors from outer bull to double ring
    for i in range(20):
        # Each sector spans 18 degrees; sector 0 (20) is centered at 90 degrees
        center_angle = 90 - (i * 18)
        start_angle = center_angle - 9
        end_angle = center_angle + 9

        # Alternate colors: even index = black/red, odd index = cream/green
        is_even = i % 2 == 0
        single_col = C_BLACK_SISAL if is_even else C_CREAM_SISAL
        ring_col = C_RED if is_even else C_GREEN

        # Inner Single (Outer Bull -> Treble In)
        draw_annular_sector(
            R_OUTER_BULL, R_TREBLE_IN, start_angle, end_angle, single_col
        )
        # Treble Ring
        draw_annular_sector(
            R_TREBLE_IN, R_TREBLE_OUT, start_angle, end_angle, ring_col
        )
        # Outer Single (Treble Out -> Double In)
        draw_annular_sector(
            R_TREBLE_OUT, R_DOUBLE_IN, start_angle, end_angle, single_col
        )
        # Double Ring
        draw_annular_sector(
            R_DOUBLE_IN, R_DOUBLE_OUT, start_angle, end_angle, ring_col
        )

    # 3. Draw Spider Webbing (Radial Wires & Concentric Rings)
    for i in range(20):
        spoke_angle = 90 - (i * 18) + 9
        draw_wire_spoke(R_OUTER_BULL, R_DOUBLE_OUT, spoke_angle)

    for radius in [
        R_DOUBLE_OUT,
        R_DOUBLE_IN,
        R_TREBLE_OUT,
        R_TREBLE_IN,
        R_NUM_RING,
    ]:
        draw_wire_circle(radius)

    # 4. Draw Bullseye (Outer 25 & Inner 50)
    draw_filled_circle(R_OUTER_BULL, C_GREEN)
    draw_wire_circle(R_OUTER_BULL)
    draw_filled_circle(R_INNER_BULL, C_RED)
    draw_wire_circle(R_INNER_BULL)

    # 5. Draw Metallic Wire Numbers around the outer ring
    for i, num in enumerate(SECTORS):
        angle = 90 - (i * 18)
        x, y = polar_to_cart(R_NUM_RING, angle)

        # Draw dark shadow behind number for 3D depth
        t.penup()
        t.goto(x + 1.5, y - 13.5)
        t.color("#000000")
        t.write(str(num), align="center", font=("Arial", 18, "bold"))

        # Draw bright metallic silver number
        t.goto(x, y - 12)
        t.color("#E6ECEF")
        t.write(str(num), align="center", font=("Arial", 18, "bold"))

    # 6. Subtle sisal grain speckles for realism
    import random

    random.seed(42)
    for _ in range(1800):
        r = random.uniform(R_OUTER_BULL + 2, R_DOUBLE_OUT - 2)
        theta = random.uniform(0, 360)
        gx, gy = polar_to_cart(r, theta)
        t.penup()
        t.goto(gx, gy)
        t.dot(1.5, "#8C7D6B" if random.random() > 0.5 else "#2E2E2E")


draw_dartboard()
screen.update()
screen.mainloop()
