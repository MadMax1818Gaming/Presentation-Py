import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#0b0d12")
screen.title("Apollo Intensa Emozione - Marble Garage")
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


def draw_line(points, col, line_w=2):
  t.penup()
  t.pencolor(col)
  t.pensize(line_w)
  t.goto(points[0][0], points[0][1])
  t.pendown()
  for px, py in points[1:]:
    t.goto(px, py)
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


def draw_ellipse(cx, cy, rx, ry, tilt_deg, fill_col, line_col="", line_w=1):
  pts = []
  rad_t = math.radians(tilt_deg)
  cos_t = math.cos(rad_t)
  sin_t = math.sin(rad_t)
  steps = 40
  for i in range(steps):
    ang = math.radians(360.0 * (i / steps))
    lx = rx * math.cos(ang)
    ly = ry * math.sin(ang)
    px = cx + lx * cos_t - ly * sin_t
    py = cy + lx * sin_t + ly * cos_t
    pts.append((px, py))
  draw_poly(pts, fill_col, line_col, line_w)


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


draw_poly([(-450, 450), (450, 450), (450, 145), (-450, 145)], "#0c0f15")
draw_poly(
    [(-385, 415), (385, 415), (330, 345), (-330, 345)], "#151b26", "#2d3748", 2
)
draw_line([(-375, 408), (375, 408)], "#fef3c7", 4)
draw_line([(-330, 348), (330, 348)], "#fde68a", 3)

draw_poly(
    [(-450, 145), (-220, 145), (-220, -76), (-450, -76)],
    "#d6d3cd",
    "#a8a29e",
    1,
)
draw_poly(
    [(220, 145), (450, 145), (450, -76), (220, -76)], "#d6d3cd", "#a8a29e", 1
)
draw_poly(
    [(-220, 145), (220, 145), (220, -76), (-220, -76)], "#141820", "#b45309", 2
)

draw_line([(-435, 130), (-380, 65), (-335, 10), (-290, -55)], "#8c877e", 2)
draw_line([(-425, 120), (-372, 56), (-328, 2)], "#b45309", 1)
draw_line([(245, 135), (305, 65), (365, 5), (425, -60)], "#8c877e", 2)
draw_line([(255, 125), (312, 56), (372, -3)], "#b45309", 1)

draw_line([(-214, 139), (214, 139)], "#fbbf24", 3)
draw_line([(-214, 139), (-214, -76)], "#d97706", 2)
draw_line([(214, 139), (214, -76)], "#d97706", 2)

draw_poly([(-450, -76), (450, -76), (450, -450), (-450, -450)], "#c7c4be")
draw_poly([(-450, -76), (450, -76), (450, -155), (-450, -155)], "#aba8a1")
draw_line([(-450, -76), (450, -76)], "#78716c", 2)

tile_y_list = [-102, -135, -178, -234, -305, -395]
for fy in tile_y_list:
  draw_line([(-450, fy), (450, fy)], "#96928b", 1)

tile_x_list = [-360, -240, -120, 0, 120, 240, 360]
for tx in tile_x_list:
  draw_line([(tx * 0.62, -76), (tx * 1.48, -450)], "#96928b", 1)

draw_line(
    [(-430, -145), (-315, -195), (-205, -275), (-85, -345), (55, -445)],
    "#8c877e",
    2,
)
draw_line([(-422, -148), (-310, -198), (-200, -278), (-80, -348)], "#b45309", 1)
draw_line([(425, -140), (290, -210), (170, -295), (20, -405)], "#8c877e", 2)
draw_line([(-245, -300), (-95, -335), (70, -385), (255, -445)], "#78716c", 2)

draw_poly(
    [
        (-360, -86),
        (-285, -72),
        (165, -78),
        (395, -110),
        (365, -132),
        (75, -156),
        (-215, -122),
        (-345, -104),
    ],
    "#262523",
)
draw_poly(
    [
        (-342, -88),
        (-268, -76),
        (145, -82),
        (372, -108),
        (338, -124),
        (68, -144),
        (-195, -116),
    ],
    "#0d0d0f",
)

draw_poly(
    [(-412, 68), (-368, 72), (-352, 48), (-398, 44)], "#0f172a", "#2563eb", 1
)
draw_poly(
    [(-256, 36), (-238, 36), (-254, 78), (-272, 78)], "#1d4ed8", "#60a5fa", 1
)
draw_poly(
    [(-184, 42), (-166, 42), (-182, 84), (-200, 84)], "#1d4ed8", "#60a5fa", 1
)

draw_poly(
    [(-406, 74), (-148, 86), (-134, 76), (-162, 66), (-394, 58)],
    "#0f1522",
    "#2563eb",
    2,
)
draw_line([(-404, 74), (-150, 86)], "#60a5fa", 2)

draw_poly(
    [(-170, 88), (-112, 91), (-102, 65), (-142, 49), (-176, 67)],
    "#0f172a",
    "#2563eb",
    2,
)
draw_line([(-169, 87), (-113, 90), (-103, 65)], "#60a5fa", 2)

draw_poly([(-152, 62), (-90, 78), (-32, 80), (-74, 62)], "#141923", "#64748b", 1)
draw_poly(
    [(-236, 40), (-140, 68), (-90, 76), (-158, 48)], "#1a2233", "#2563eb", 1
)

rear_haunch_top = eval_bezier((-354, -22), (-332, 22), (-272, 44), (-188, 44), 16)
rear_haunch = (
    [(-362, -74)]
    + rear_haunch_top
    + [(-154, 18), (-182, -56), (-308, -82)]
)
draw_poly(rear_haunch, "#323842", "#525b6b", 1)
draw_line(
    eval_bezier((-346, -14), (-322, 22), (-268, 41), (-190, 41), 16),
    "#94a3b8",
    2,
)

draw_poly(
    [(-364, -48), (-346, -48), (-342, -88), (-370, -86)],
    "#1d4ed8",
    "#60a5fa",
    1,
)

roof_curve = eval_bezier((-142, 54), (-68, 78), (24, 78), (126, 44), 16)
hood_curve = eval_bezier((126, 44), (208, 36), (275, 22), (332, -26), 16)
far_fender_crest = eval_bezier((238, 26), (288, 36), (338, 22), (358, -22), 14)

draw_poly(
    far_fender_crest + [(342, -32), (245, 16)],
    "#1e2530",
    "#3b82f6",
    1,
)
draw_line(
    eval_bezier((244, 26), (290, 34), (336, 20), (355, -20), 14), "#60a5fa", 2
)

body_shell = (
    [(-256, -80), (-242, -30), (-205, 18)]
    + roof_curve
    + hood_curve[1:]
    + [
        (366, -64),
        (356, -92),
        (172, -108),
        (146, -48),
        (96, -18),
        (44, -48),
        (24, -108),
        (-208, -86),
    ]
)
draw_poly(body_shell, "#262c36", "#475569", 1)

hood_center = (
    eval_bezier((122, 42), (195, 32), (262, 18), (338, -36), 16)
    + [(362, -62), (242, -48), (154, -12), (98, 26)]
)
draw_poly(hood_center, "#1c222b", "#475569", 1)

draw_poly([(124, 41), (334, -32), (342, -38), (136, 37)], "#b91c1c")
draw_line([(126, 40), (336, -33)], "#f8fafc", 1)
draw_line([(135, 37), (341, -37)], "#2563eb", 1)

draw_poly([(176, 16), (236, 2), (248, -14), (188, 0)], "#0c0f15", "#64748b", 1)
draw_line([(190, 6), (238, -6)], "#475569", 2)

fender_arch_outer = eval_bezier((24, -44), (56, 18), (132, 28), (206, -14), 18)
fender_arch_inner = eval_bezier((206, -14), (158, -32), (126, -38), (98, -18), 14)
fender_arch_lower = eval_bezier((98, -18), (66, -22), (44, -44), (24, -44), 12)
draw_poly(fender_arch_outer + fender_arch_inner + fender_arch_lower, "#225e55")

fender_teal_band = (
    eval_bezier((48, -10), (92, 18), (152, 18), (198, -12), 16)
    + eval_bezier((198, -12), (152, 4), (94, 4), (48, -10), 16)
)
draw_poly(fender_teal_band, "#348578")
draw_line(
    eval_bezier((44, -12), (90, 19), (154, 19), (202, -13), 16), "#6ee7b7", 2
)

windshield_top = eval_bezier((-32, 70), (34, 70), (92, 54), (124, 32), 16)
windshield_pts = windshield_top + [(62, 18), (-16, 22), (-64, 46)]
draw_poly(windshield_pts, "#0c111b", "#64748b", 1)

draw_poly(
    [(-26, 69), (34, 68), (118, 34), (108, 30), (30, 61), (-24, 63)],
    "#991b1b",
)
draw_poly([(18, 59), (74, 43), (50, 24), (-2, 29)], "#1e3a8a")
draw_poly([(32, 55), (64, 45), (52, 26), (18, 29)], "#60a5fa")

draw_poly(
    [(-126, 48), (-50, 66), (-18, 27), (-94, 23)], "#0f1520", "#64748b", 1
)
draw_poly([(-88, 25), (-72, 52), (-55, 50), (-64, 25)], "#1e293b")
draw_line([(-118, 46), (-54, 62)], "#93c5fd", 2)

side_cavern_top = eval_bezier(
    (-208, -36), (-145, 14), (-85, 18), (-34, 17), 14
)
side_cavern = side_cavern_top + [(18, -42), (-12, -80), (-188, -76)]
draw_poly(side_cavern, "#0b0e14", "#1d4ed8", 1)

aero_bridge_top = eval_bezier((-186, -32), (-126, 6), (-78, 10), (-40, 8), 14)
aero_bridge = aero_bridge_top + [(-110, -44), (-180, -52)]
draw_poly(aero_bridge, "#1d4ed8", "#60a5fa", 1)
draw_poly([(-176, -34), (-128, -2), (-86, -3), (-136, -40)], "#080b10")

draw_poly(
    [(-204, -78), (22, -104), (18, -112), (-208, -85)], "#1d4ed8", "#60a5fa", 1
)
draw_poly(
    [(-22, -100), (22, -110), (26, -48), (6, -48)], "#262c36", "#60a5fa", 1
)

nose_intake_cavern = [
    (168, -56),
    (252, -48),
    (362, -62),
    (354, -92),
    (174, -106),
]
draw_poly(nose_intake_cavern, "#090c14", "#1d4ed8", 1)

nose_blue_winglet = [
    (176, -62),
    (234, -56),
    (266, -86),
    (182, -98),
]
draw_poly(nose_blue_winglet, "#1e3a8a", "#60a5fa", 1)

splitter_base = eval_bezier(
    (166, -108), (272, -108), (355, -102), (398, -86), 14
)
draw_poly(
    splitter_base + [(372, -78), (172, -98)],
    "#1d4ed8",
    "#60a5fa",
    1,
)
draw_line(splitter_base, "#93c5fd", 2)

draw_poly(
    [(356, -82), (414, -78), (406, -68), (350, -72)], "#262c36", "#cbd5e1", 1
)
draw_line([(346, -54), (368, -58)], "#dc2626", 3)

draw_poly(
    [(164, -44), (226, -56), (220, -65), (160, -53)], "#1d4ed8", "#60a5fa", 1
)
draw_poly(
    [(174, -28), (234, -42), (228, -49), (170, -35)], "#141923", "#60a5fa", 1
)

draw_poly(
    [(192, -14), (276, -34), (260, -45), (184, -25)], "#090d14", "#94a3b8", 1
)
draw_line([(190, -20), (268, -39)], "#e0f2fe", 3)
draw_circle_centered(222, -28, 2, "#ffffff")
draw_circle_centered(242, -33, 2, "#ffffff")

draw_line([(-44, 20), (-60, 33)], "#0f172a", 3)
draw_poly(
    [(-84, 31), (-46, 31), (-50, 41), (-80, 39)], "#1d4ed8", "#93c5fd", 1
)
draw_poly(
    [(106, 33), (134, 33), (131, 41), (108, 39)], "#1d4ed8", "#93c5fd", 1
)


def draw_wheel(cx, cy, rx, ry, tilt_deg):
  draw_ellipse(cx - 3, cy + 2, rx + 6, ry + 5, tilt_deg, "#090b10")
  draw_ellipse(cx, cy, rx, ry, tilt_deg, "#161920", "#334155", 2)
  draw_ellipse(
      cx, cy, rx * 0.78, ry * 0.78, tilt_deg, "#0d1016", "#64748b", 1
  )

  rim_rx = rx * 0.73
  rim_ry = ry * 0.73
  draw_ellipse(cx, cy, rim_rx, rim_ry, tilt_deg, "#1e2530", "#cbd5e1", 2)

  draw_ellipse(
      cx - 2,
      cy,
      rim_rx * 0.84,
      rim_ry * 0.84,
      tilt_deg,
      "#64748b",
      "#94a3b8",
      1,
  )
  draw_poly(
      [
          (cx - rim_rx * 0.72, cy + rim_ry * 0.18),
          (cx - rim_rx * 0.34, cy + rim_ry * 0.62),
          (cx - rim_rx * 0.15, cy + rim_ry * 0.42),
          (cx - rim_rx * 0.52, cy + rim_ry * 0.04),
      ],
      "#1e293b",
      "#94a3b8",
      1,
  )

  rad_t = math.radians(tilt_deg)
  cos_t = math.cos(rad_t)
  sin_t = math.sin(rad_t)

  for i in range(5):
    base_deg = i * 72 + 16
    for off_deg in [-14, 14]:
      a1 = math.radians(base_deg + off_deg * 0.5)
      a2 = math.radians(base_deg + off_deg)

      lx1 = rim_rx * 0.25 * math.cos(a1)
      ly1 = rim_ry * 0.25 * math.sin(a1)
      lx2 = rim_rx * 0.94 * math.cos(a2)
      ly2 = rim_ry * 0.94 * math.sin(a2)

      px1 = cx + lx1 * cos_t - ly1 * sin_t
      py1 = cy + lx1 * sin_t + ly1 * cos_t
      px2 = cx + lx2 * cos_t - ly2 * sin_t
      py2 = cy + lx2 * sin_t + ly2 * cos_t

      draw_line([(px1, py1), (px2, py2)], "#e2e8f0", 3)
      draw_line([(px1 + 1, py1), (px2 + 1, py2)], "#94a3b8", 1)

  draw_ellipse(
      cx, cy, rim_rx * 0.25, rim_ry * 0.25, tilt_deg, "#1d4ed8", "#93c5fd", 2
  )
  draw_ellipse(cx, cy, rim_rx * 0.11, rim_ry * 0.11, tilt_deg, "#60a5fa")


draw_wheel(92, -62, 47, 56, -5)
draw_wheel(-282, -38, 33, 44, -4)

screen.update()
turtle.done()
