import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#090c12")
screen.title("Koenigsegg Regera - Detailed Profile")
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def draw_poly(points, fill_col, line_col="", line_w=1):
  t.penup()
  if line_col:
    t.pencolor(line_col)
    t.pensize(line_w)
  else:
    t.pencolor(fill_col)
    t.pensize(1)
  t.fillcolor(fill_col)
  t.goto(points[0][0], points[0][1])
  t.pendown()
  t.begin_fill()
  for px, py in points[1:]:
    t.goto(px, py)
  t.goto(points[0][0], points[0][1])
  t.end_fill()
  t.penup()


def draw_circle_centered(cx, cy, r, fill_col, line_col="", line_w=1):
  t.penup()
  t.goto(cx, cy - r)
  t.setheading(0)
  if line_col:
    t.pencolor(line_col)
    t.pensize(line_w)
  else:
    t.pencolor(fill_col)
    t.pensize(1)
  t.fillcolor(fill_col)
  t.pendown()
  t.begin_fill()
  t.circle(r)
  t.end_fill()
  t.penup()


def draw_arc_ring(cx, cy, r, start_deg, end_deg, col, line_w=2):
  t.penup()
  t.pencolor(col)
  t.pensize(line_w)
  steps = 36
  for i in range(steps + 1):
    ang = math.radians(start_deg + (end_deg - start_deg) * (i / steps))
    px = cx + r * math.cos(ang)
    py = cy + r * math.sin(ang)
    if i == 0:
      t.goto(px, py)
      t.pendown()
    else:
      t.goto(px, py)
  t.penup()


def draw_line(points, col, line_w=2):
  t.penup()
  t.pencolor(col)
  t.pensize(line_w)
  t.goto(points[0][0], points[0][1])
  t.pendown()
  for px, py in points[1:]:
    t.goto(px, py)
  t.penup()


def eval_bezier(p0, p1, p2, p3, steps):
  pts = []
  for i in range(steps + 1):
    u = i / steps
    v = 1.0 - u
    x = (
        (v * v * v) * p0[0]
        + 3 * (v * v) * u * p1[0]
        + 3 * v * (u * u) * p2[0]
        + (u * u * u) * p3[0]
    )
    y = (
        (v * v * v) * p0[1]
        + 3 * (v * v) * u * p1[1]
        + 3 * v * (u * u) * p2[1]
        + (u * u * u) * p3[1]
    )
    pts.append((x, y))
  return pts


# Showroom studio backdrop & floor reflection gradient
draw_poly([(-450, 450), (450, 450), (450, -108), (-450, -108)], "#0b0f17")
draw_poly([(-450, -108), (450, -108), (450, -450), (-450, -450)], "#111622")
draw_poly([(-450, -108), (450, -108), (450, -165), (-450, -165)], "#161d2c")
draw_line([(-450, -108), (450, -108)], "#263147", 2)

# Overhead studio softbox light bar
draw_poly([(-310, 295), (310, 295), (285, 282), (-285, 282)], "#1e293b")
draw_line([(-280, 286), (280, 286)], "#94a3b8", 3)

# Soft multi-layer ground shadow under the car
draw_poly([(-412, -108), (412, -108), (392, -124), (-392, -124)], "#07090e")
draw_poly([(-385, -108), (385, -108), (368, -118), (-368, -118)], "#030407")

# Top-mounted active rear wing (swan-neck carbon pylons & airfoil)
draw_poly([(296, 16), (314, 16), (336, 78), (322, 78)], "#141923", "#475569", 1)
draw_poly(
    [(280, 84), (384, 94), (394, 83), (368, 72), (282, 73)],
    "#0e131c",
    "#64748b",
    1,
)
draw_line([(282, 85), (384, 95)], "#cbd5e1", 2)

# Smooth sculpted roofline & hood curves using cubic Bezier points
front_nose = eval_bezier((-402, -62), (-404, -38), (-378, -24), (-328, -14), 14)
hood_curve = eval_bezier((-328, -14), (-268, -3), (-212, 5), (-168, 12), 14)
windshield_roof = eval_bezier((-168, 12), (-112, 66), (-45, 86), (35, 84), 18)
rear_deck = eval_bezier((35, 84), (118, 76), (185, 42), (352, 20), 18)
rear_fascia = eval_bezier((352, 20), (382, 12), (395, -24), (394, -68), 12)

# Rear wheel arch curve (cx=248, cy=-60, r=62)
rear_arch = []
for i in range(17):
  ang = math.radians(15 + 150 * (i / 16))
  rear_arch.append((248 + 62 * math.cos(ang), -60 + 62 * math.sin(ang)))

# Front wheel arch curve (cx=-248, cy=-60, r=62)
front_arch = []
for i in range(17):
  ang = math.radians(15 + 150 * (i / 16))
  front_arch.append((-248 + 62 * math.cos(ang), -60 + 62 * math.sin(ang)))

# Complete main body shell polygon
main_body = (
    front_nose
    + hood_curve[1:]
    + windshield_roof[1:]
    + rear_deck[1:]
    + rear_fascia[1:]
    + [(372, -84), (308, -84)]
    + rear_arch
    + [(188, -84), (-188, -84)]
    + front_arch
    + [(-308, -84), (-385, -84)]
)
draw_poly(main_body, "#a61425", "#e11d48", 2)

# Mid-body metallic Candy Apple Red tonal layer
mid_body_top = (
    eval_bezier((-392, -46), (-352, -24), (-265, -8), (-168, 10), 16)
    + eval_bezier((-168, 10), (-95, 58), (-25, 78), (55, 76), 16)
    + eval_bezier((55, 76), (145, 62), (225, 34), (350, 17), 16)
)
mid_body_bottom = [
    (382, -55),
    (308, -55),
    (295, -14),
    (248, 2),
    (201, -14),
    (186, -55),
    (-186, -55),
    (-201, -14),
    (-248, 2),
    (-295, -14),
    (-308, -55),
    (-390, -55),
]
draw_poly(mid_body_top + mid_body_bottom, "#cf1b30")

# Upper shoulder specular reflection band (simulates curved clearcoat)
highlight_band = (
    eval_bezier((-365, -26), (-290, -10), (-215, 2), (-165, 11), 14)
    + eval_bezier((-165, 11), (-102, 58), (-35, 79), (48, 78), 14)
    + eval_bezier((48, 78), (138, 66), (222, 36), (344, 18), 14)
    + eval_bezier((344, 14), (220, 29), (136, 56), (48, 68), 14)
    + eval_bezier((48, 68), (-35, 69), (-100, 49), (-162, 7), 14)
    + eval_bezier((-162, 7), (-212, -2), (-288, -14), (-362, -30), 14)
)
draw_poly(highlight_band, "#e8354a")

# Crisp studio horizon rim highlight along top silhouette
rim_highlight = (
    eval_bezier((-375, -25), (-295, -9), (-218, 4), (-166, 12), 14)
    + eval_bezier((-166, 12), (-108, 66), (-42, 85), (36, 83), 16)
    + eval_bezier((36, 83), (120, 75), (188, 42), (348, 20), 16)
)
draw_line(rim_highlight, "#fda4af", 2)

# Exposed central carbon-fiber hood & roof stripe
draw_poly(
    [(-368, -32), (-265, -10), (-175, 8), (-195, 3), (-280, -15), (-378, -36)],
    "#141923",
    "#334155",
    1,
)

# Wrap-around fighter-jet canopy & dark tinted side glass
canopy_glass = (
    eval_bezier((-165, 11), (-108, 63), (-42, 80), (35, 78), 16)
    + eval_bezier((35, 78), (95, 74), (132, 52), (146, 38), 12)
    + [(108, 15), (-12, 11), (-142, 7)]
)
draw_poly(canopy_glass, "#0a0e14", "#64748b", 2)

# Interior cockpit detail visible through glass (carbon bucket seat & headrest)
draw_poly(
    [(-22, 13), (-8, 52), (10, 54), (16, 14)],
    "#1e2533",
    "#334155",
    1,
)
draw_poly([(-4, 52), (8, 53), (10, 62), (-2, 61)], "#991b1b")

# Curved glass reflections
draw_poly(
    [(-142, 13), (-96, 54), (-64, 68), (-106, 15)],
    "#1e3a5f",
)
draw_poly(
    [(-124, 14), (-86, 52), (-72, 58), (-108, 15)],
    "#7dd3fc",
)
draw_poly(
    [(-48, 14), (-22, 66), (-8, 68), (-32, 14)],
    "#38bdf8",
)

# Roof air intake scoop & carbon B-pillar fin
draw_poly(
    [(32, 78), (86, 74), (138, 44), (106, 36), (62, 62)],
    "#121721",
    "#475569",
    1,
)
draw_line([(36, 77), (86, 73), (135, 44)], "#94a3b8", 1)

# Sculpted door panel shut-line & deep aerodynamic air channel
door_recess = (
    eval_bezier((-92, 6), (-25, 7), (45, 9), (125, 16), 14)
    + [(162, -26), (126, -56), (-78, -56), (-108, -24)]
)
draw_poly(door_recess, "#7f0f1d", "#f43f5e", 1)

# Lower door specular sweep
draw_poly(
    [(-85, -36), (118, -36), (132, -48), (-76, -48)],
    "#b91c2e",
)

# Carbon-fiber side intake vent with dual aero splitters
draw_poly(
    [(76, 8), (144, 21), (166, -24), (108, -32)],
    "#090c12",
    "#475569",
    2,
)
draw_line([(92, -3), (150, 7)], "#64748b", 2)
draw_line([(98, -14), (156, -6)], "#64748b", 2)

# Door shut-line & flush handle
draw_line([(-105, 8), (-118, -24), (-92, -68)], "#4c0519", 2)
draw_line([(56, 8), (64, -26), (48, -68)], "#4c0519", 2)
draw_poly([(24, -4), (46, -2), (44, -8), (22, -9)], "#1e293b", "#94a3b8", 1)

# Aerodynamic carbon side mirror on twin-stalk mount
draw_line([(-96, 10), (-110, 24)], "#0f172a", 3)
draw_poly(
    [(-124, 23), (-96, 23), (-98, 33), (-121, 31)],
    "#cf1b30",
    "#fda4af",
    1,
)

# Full-length exposed carbon-fiber lower aero skirt, front splitter & rear diffuser
draw_poly(
    [
        (-418, -86),
        (-312, -86),
        (-312, -95),
        (-412, -95),
    ],
    "#0f131c",
    "#475569",
    1,
)
# Front carbon dive-plane canard
draw_poly(
    [(-392, -62), (-354, -68), (-358, -75), (-395, -70)],
    "#141923",
    "#64748b",
    1,
)
# Side carbon rocker panel
draw_poly(
    [(-184, -76), (184, -76), (180, -90), (-180, -90)],
    "#0f131c",
    "#334155",
    1,
)
# Gold/amber Regera livery accent pinstripe along carbon skirt
draw_line([(-414, -86), (-314, -86)], "#f59e0b", 2)
draw_line([(-182, -76), (182, -76)], "#f59e0b", 2)
draw_line([(312, -85), (398, -85)], "#f59e0b", 2)

# Rear carbon diffuser & vertical aero strakes
draw_poly(
    [(308, -74), (396, -74), (406, -94), (314, -98)],
    "#0c1017",
    "#475569",
    1,
)
diffuser_fins = [324, 344, 364, 384]
for fin_x in diffuser_fins:
  draw_line([(fin_x, -84), (fin_x + 7, -104)], "#64748b", 3)


# Center-exit titanium/Akrapovic exhaust outlet
draw_poly(
    [(388, -74), (404, -74), (406, -84), (388, -84)],
    "#334155",
    "#cbd5e1",
    1,
)

# Signature Koenigsegg constellation LED headlight cluster
draw_poly(
    [(-376, -34), (-304, -18), (-316, -36), (-380, -45)],
    "#090d14",
    "#94a3b8",
    1,
)
draw_line([(-374, -39), (-314, -25)], "#38bdf8", 3)
for lx, ly in [(-324, -27), (-337, -30), (-350, -33), (-363, -36)]:
  draw_circle_centered(lx, ly, 2, "#f8fafc")

# Sleek LED taillight blade
draw_poly(
    [(356, 15), (388, 1), (384, -12), (348, 2)],
    "#991b1b",
    "#fca5a5",
    1,
)
draw_line([(358, 8), (384, -4)], "#fef08a", 2)

# Front fender vents & Koenigsegg shield badge
draw_line([(-296, -16), (-286, -24)], "#090c12", 2)
draw_line([(-288, -14), (-278, -22)], "#090c12", 2)
draw_poly(
    [(-338, -20), (-330, -18), (-331, -25), (-337, -26)],
    "#f59e0b",
    "#fef08a",
    1,
)


def draw_aircore_wheel(cx, cy, is_front):
  # Deep wheel well shadow
  draw_circle_centered(cx, cy, 61, "#05070a")
  # Michelin Pilot Sport 4S tire sidewall & tread shoulder
  draw_circle_centered(cx, cy, 55, "#12161f", "#273042", 2)
  draw_arc_ring(cx, cy, 51, 35, 145, "#334155", 2)
  draw_circle_centered(cx, cy, 42, "#0b0e14", "#475569", 1)

  # Carbon-fiber wheel barrel rim
  draw_circle_centered(cx, cy, 38, "#161d29", "#94a3b8", 2)

  # Ventilated carbon-ceramic brake rotor & cooling holes
  draw_circle_centered(cx, cy, 30, "#475569", "#64748b", 1)
  draw_circle_centered(cx, cy, 23, "#334155")
  for d_ang in range(0, 360, 30):
    rad = math.radians(d_ang)
    hx = cx + 26 * math.cos(rad)
    hy = cy + 26 * math.sin(rad)
    draw_circle_centered(hx, hy, 1, "#0f172a")

  # Gold/Amber Koenigsegg 6-piston brake caliper
  if is_front:
    caliper_pts = [
        (cx + 12, cy + 24),
        (cx + 26, cy + 10),
        (cx + 18, cy + 2),
        (cx + 6, cy + 16),
    ]
  else:
    caliper_pts = [
        (cx - 26, cy + 10),
        (cx - 12, cy + 24),
        (cx - 6, cy + 16),
        (cx - 18, cy + 2),
    ]
  draw_poly(caliper_pts, "#d97706", "#fde68a", 1)

  # Hollow 5-spoke Aircore carbon wheel spokes with metallic edge highlights
  for i in range(5):
    base_deg = i * 72 + 18
    ang_c = math.radians(base_deg)
    ang_l = math.radians(base_deg - 11)
    ang_r = math.radians(base_deg + 11)
    p1 = (cx + 10 * math.cos(ang_l), cy + 10 * math.sin(ang_l))
    p2 = (cx + 36 * math.cos(ang_c - 0.09), cy + 36 * math.sin(ang_c - 0.09))
    p3 = (cx + 36 * math.cos(ang_c + 0.09), cy + 36 * math.sin(ang_c + 0.09))
    p4 = (cx + 10 * math.cos(ang_r), cy + 10 * math.sin(ang_r))
    draw_poly([p1, p2, p3, p4], "#0f141d", "#94a3b8", 1)

    # Inner spoke cutout detail
    ip1 = (cx + 15 * math.cos(ang_c - 0.04), cy + 15 * math.sin(ang_c - 0.04))
    ip2 = (cx + 31 * math.cos(ang_c - 0.03), cy + 31 * math.sin(ang_c - 0.03))
    ip3 = (cx + 31 * math.cos(ang_c + 0.03), cy + 31 * math.sin(ang_c + 0.03))
    ip4 = (cx + 15 * math.cos(ang_c + 0.04), cy + 15 * math.sin(ang_c + 0.04))
    draw_poly([ip1, ip2, ip3, ip4], "#334155")

  # Center-lock wheel hub & gold Koenigsegg emblem
  draw_circle_centered(cx, cy, 10, "#1e293b", "#cbd5e1", 2)
  draw_circle_centered(cx, cy, 5, "#f59e0b", "#fef08a", 1)


# Draw front and rear wheels
draw_aircore_wheel(-248, -60, True)
draw_aircore_wheel(248, -60, False)

screen.update()
turtle.done()
