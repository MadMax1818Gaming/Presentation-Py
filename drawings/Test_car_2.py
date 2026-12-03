import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#0b0d12")
screen.title("Apollo IE - Marble Showroom")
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


draw_poly([(-450, 450), (450, 450), (450, 130), (-450, 130)], "#0c0f14")
draw_poly(
    [(-390, 420), (390, 420), (335, 340), (-335, 340)], "#141923", "#2d3748", 2
)
draw_line([(-380, 412), (380, 412)], "#fef3c7", 4)
draw_line([(-335, 344), (335, 344)], "#fde68a", 3)

draw_poly(
    [(-450, 130), (-210, 130), (-210, -82), (-450, -82)],
    "#d6d3cd",
    "#a8a29e",
    1,
)
draw_poly(
    [(210, 130), (450, 130), (450, -82), (210, -82)], "#d6d3cd", "#a8a29e", 1
)
draw_poly(
    [(-210, 130), (210, 130), (210, -82), (-210, -82)], "#141820", "#b45309", 2
)

draw_line([(-435, 115), (-375, 45), (-320, -15), (-250, -75)], "#78716c", 2)
draw_line([(-420, 105), (-365, 38), (-310, -22)], "#d97706", 1)
draw_line([(235, 120), (295, 50), (365, -10), (430, -70)], "#78716c", 2)
draw_line([(250, 110), (305, 42), (375, -18)], "#d97706", 1)

draw_line([(-204, 124), (204, 124)], "#fbbf24", 3)
draw_line([(-204, 124), (-204, -82)], "#d97706", 2)
draw_line([(204, 124), (204, -82)], "#d97706", 2)

draw_poly([(-450, -82), (450, -82), (450, -450), (-450, -450)], "#c7c4be")
draw_poly([(-450, -82), (450, -82), (450, -165), (-450, -165)], "#a8a59e")
draw_line([(-450, -82), (450, -82)], "#78716c", 2)

tile_y_list = [-108, -142, -186, -242, -315, -405]
for fy in tile_y_list:
  draw_line([(-450, fy), (450, fy)], "#96928b", 1)

tile_x_list = [-360, -240, -120, 0, 120, 240, 360]
for tx in tile_x_list:
  draw_line([(tx * 0.62, -82), (tx * 1.48, -450)], "#96928b", 1)

draw_line(
    [(-430, -155), (-310, -205), (-195, -285), (-75, -355), (65, -445)],
    "#8c877e",
    3,
)
draw_line([(-420, -158), (-305, -208), (-190, -288), (-70, -358)], "#b45309", 1)
draw_line([(425, -150), (285, -220), (165, -305), (15, -415)], "#8c877e", 3)
draw_line([(-240, -310), (-90, -345), (75, -395), (260, -445)], "#78716c", 2)

draw_poly([(-310, -96), (345, -120), (310, -185), (-275, -165)], "#85827c")
draw_line([(165, -138), (340, -120)], "#1e3a8a", 3)
draw_line([(-295, -98), (-125, -135)], "#1e3a8a", 3)

draw_poly(
    [
        (-365, -88),
        (-265, -76),
        (165, -84),
        (378, -118),
        (332, -142),
        (68, -162),
        (-198, -130),
        (-352, -104),
    ],
    "#262523",
)
draw_poly(
    [
        (-342, -88),
        (-248, -80),
        (145, -88),
        (352, -116),
        (305, -134),
        (58, -150),
        (-182, -124),
    ],
    "#0f0f10",
)

draw_ellipse(332, -102, 22, 32, -4, "#12151c", "#334155", 1)

draw_poly(
    [(-406, 66), (-356, 72), (-342, 50), (-392, 44)], "#0f172a", "#3b82f6", 1
)
draw_poly([(-258, 30), (-240, 30), (-258, 76), (-274, 76)], "#1e3a8a")
draw_poly([(-188, 36), (-170, 36), (-186, 82), (-204, 82)], "#1e3a8a")

draw_poly(
    [(-398, 72), (-154, 84), (-140, 74), (-166, 64), (-386, 56)],
    "#111622",
    "#3b82f6",
    2,
)
draw_line([(-396, 72), (-156, 84)], "#93c5fd", 2)

draw_poly(
    [(-172, 86), (-114, 89), (-105, 64), (-144, 48), (-178, 66)],
    "#0f172a",
    "#3b82f6",
    2,
)
draw_line([(-171, 85), (-115, 88), (-106, 64)], "#60a5fa", 2)

rear_haunch_pts = (
    [(-356, -74), (-350, -24)]
    + eval_bezier((-350, -24), (-328, 18), (-268, 42), (-188, 42), 14)
    + [(-154, 16), (-182, -58), (-305, -82)]
)
draw_poly(rear_haunch_pts, "#262b34", "#475569", 1)
draw_line(
    eval_bezier((-342, -16), (-318, 18), (-264, 39), (-190, 39), 14),
    "#94a3b8",
    2,
)

draw_poly(
    [(-356, -50), (-338, -50), (-334, -86), (-362, -84)],
    "#1d4ed8",
    "#60a5fa",
    1,
)

draw_poly(
    [(-156, 60), (-92, 76), (-32, 78), (-76, 60)], "#141923", "#64748b", 1
)
draw_poly(
    [(-238, 38), (-142, 66), (-92, 74), (-160, 46)], "#1a2233", "#3b82f6", 1
)

roof_curve = eval_bezier((-142, 52), (-68, 76), (25, 76), (128, 42), 16)
hood_curve = eval_bezier((128, 42), (218, 26), (305, 4), (354, -46), 16)
body_shell = (
    [(-256, -80), (-242, -30), (-205, 16)]
    + roof_curve
    + hood_curve[1:]
    + [
        (356, -64),
        (322, -82),
        (162, -102),
        (138, -48),
        (92, -22),
        (42, -48),
        (22, -104),
        (-208, -86),
    ]
)
draw_poly(body_shell, "#222730", "#475569", 1)

fender_arch_curve = eval_bezier((28, -42), (58, 12), (124, 24), (188, -6), 18)
fender_inner_curve = eval_bezier((188, -6), (148, -26), (118, -36), (94, -18), 14)
fender_lower_curve = eval_bezier((94, -18), (64, -22), (44, -42), (28, -42), 12)
draw_poly(fender_arch_curve + fender_inner_curve + fender_lower_curve, "#1e564f")

fender_shine = eval_bezier(
    (48, -10), (88, 14), (142, 16), (182, -5), 16
) + eval_bezier((182, -5), (142, 3), (90, 3), (48, -10), 16)
draw_poly(fender_shine, "#2b7a70")
draw_line(
    eval_bezier((44, -12), (86, 15), (144, 17), (186, -5), 16), "#5eead4", 2
)

draw_poly([(114, 34), (318, -24), (326, -30), (126, 30)], "#b91c1c")
draw_line([(116, 33), (320, -25)], "#e2e8f0", 1)
draw_line([(125, 30), (325, -29)], "#2563eb", 1)

draw_poly([(178, 8), (235, -5), (246, -19), (190, -6)], "#0d1017", "#475569", 1)

windshield_top = eval_bezier((-32, 68), (34, 68), (92, 52), (126, 30), 16)
windshield_pts = windshield_top + [(62, 16), (-16, 20), (-64, 44)]
draw_poly(windshield_pts, "#0c111b", "#64748b", 1)

draw_poly(
    [(-26, 67), (34, 66), (120, 32), (110, 28), (30, 59), (-24, 61)],
    "#991b1b",
)
draw_poly([(18, 57), (74, 41), (50, 22), (-2, 27)], "#1e3a8a")
draw_poly([(32, 53), (64, 43), (52, 24), (18, 27)], "#60a5fa")

draw_poly(
    [(-126, 46), (-50, 64), (-18, 25), (-94, 21)], "#0f1520", "#64748b", 1
)
draw_poly([(-88, 23), (-72, 50), (-55, 48), (-64, 23)], "#1e293b")
draw_line([(-118, 44), (-54, 60)], "#93c5fd", 2)

side_cavern_top = eval_bezier(
    (-208, -36), (-145, 12), (-85, 16), (-34, 15), 14
)
side_cavern = side_cavern_top + [(18, -42), (-12, -80), (-188, -76)]
draw_poly(side_cavern, "#0b0e14", "#1d4ed8", 1)

aero_bridge_top = eval_bezier((-186, -32), (-126, 4), (-78, 8), (-40, 6), 14)
aero_bridge = aero_bridge_top + [(-110, -44), (-180, -52)]
draw_poly(aero_bridge, "#1d4ed8", "#60a5fa", 1)
draw_poly([(-176, -34), (-128, -4), (-86, -5), (-136, -40)], "#080b10")

draw_poly(
    [(-204, -78), (18, -98), (14, -107), (-208, -85)], "#1d4ed8", "#60a5fa", 1
)
draw_poly(
    [(-20, -96), (18, -104), (24, -50), (5, -50)], "#1e293b", "#60a5fa", 1
)

splitter_front = eval_bezier(
    (154, -104), (265, -96), (345, -86), (384, -68), 14
)
draw_poly(
    splitter_front + [(350, -61), (158, -92)],
    "#1e3a8a",
    "#60a5fa",
    1,
)
draw_line(splitter_front, "#93c5fd", 2)

draw_poly(
    [(342, -66), (394, -61), (388, -52), (336, -57)], "#1f2937", "#94a3b8", 1
)
draw_line([(332, -46), (352, -50)], "#dc2626", 3)

draw_poly(
    [(148, -42), (212, -52), (206, -61), (144, -51)], "#1d4ed8", "#60a5fa", 1
)
draw_poly(
    [(158, -26), (218, -38), (212, -45), (154, -33)], "#141923", "#60a5fa", 1
)

draw_poly(
    [(178, -12), (264, -30), (248, -41), (170, -23)], "#090d14", "#94a3b8", 1
)
draw_line([(176, -18), (255, -35)], "#e0f2fe", 3)
draw_circle_centered(208, -25, 2, "#ffffff")
draw_circle_centered(228, -29, 2, "#ffffff")
draw_line([(312, -16), (348, -25)], "#e0f2fe", 2)

draw_line([(-44, 18), (-60, 31)], "#0f172a", 3)
draw_poly(
    [(-84, 29), (-46, 29), (-50, 39), (-80, 37)], "#1d4ed8", "#93c5fd", 1
)
draw_poly(
    [(106, 31), (134, 31), (131, 39), (108, 37)], "#1d4ed8", "#93c5fd", 1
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


draw_wheel(88, -60, 45, 53, -5)
draw_wheel(-276, -38, 32, 42, -4)

screen.update()
turtle.done()
