import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#090b10")
screen.title("Apollo IE - Luxury Marble Garage")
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


def draw_ellipse_tilted(cx, cy, rx, ry, tilt_deg, fill_col, line_col="", line_w=1):
  pts = []
  rad_t = math.radians(tilt_deg)
  cos_t = math.cos(rad_t)
  sin_t = math.sin(rad_t)
  steps = 36
  for i in range(steps):
    ang = math.radians(360.0 * (i / steps))
    lx = rx * math.cos(ang)
    ly = ry * math.sin(ang)
    px = cx + lx * cos_t - ly * sin_t
    py = cy + lx * sin_t + ly * cos_t
    pts.append((px, py))
  draw_poly(pts, fill_col, line_col, line_w)


draw_poly([(-450, 450), (450, 450), (450, 145), (-450, 145)], "#0b0e15")
draw_poly([(-380, 415), (380, 415), (330, 345), (-330, 345)], "#121722", "#263042", 2)
draw_poly([(-310, 330), (310, 330), (275, 275), (-275, 275)], "#121722", "#263042", 2)

draw_line([(-365, 405), (365, 405)], "#e0f2fe", 4)
draw_line([(-335, 355), (335, 355)], "#bae6fd", 3)
draw_line([(-295, 320), (295, 320)], "#e0f2fe", 3)
draw_line([(-278, 282), (278, 282)], "#7dd3fc", 2)

draw_poly([(-450, 145), (450, 145), (450, -88), (-450, -88)], "#11151f")
wall_slabs = [-450, -270, -90, 90, 270, 450]
for i in range(5):
  x1 = wall_slabs[i]
  x2 = wall_slabs[i + 1]
  draw_poly([(x1, 145), (x2, 145), (x2, -88), (x1, -88)], "#141924", "#273145", 1)

draw_line([(-430, 125), (-360, 45), (-310, -25), (-280, -80)], "#334155", 2)
draw_line([(-415, 110), (-350, 35), (-300, -30)], "#d97706", 1)
draw_line([(290, 130), (355, 55), (410, -10), (440, -75)], "#334155", 2)
draw_line([(305, 115), (365, 42), (420, -20)], "#d97706", 1)

draw_poly([(-185, 120), (185, 120), (185, -88), (-185, -88)], "#0c1018", "#f59e0b", 2)
draw_line([(-180, 116), (180, 116)], "#fde68a", 3)
draw_line([(-180, 116), (-180, -88)], "#f59e0b", 2)
draw_line([(180, 116), (180, -88)], "#f59e0b", 2)

draw_poly([(-450, 220), (-395, 220), (-395, -95), (-450, -95)], "#1b2232", "#475569", 2)
draw_poly([(395, 220), (450, 220), (450, -95), (395, -95)], "#1b2232", "#475569", 2)
draw_line([(-398, 215), (-398, -92)], "#f59e0b", 2)
draw_line([(398, 215), (398, -92)], "#f59e0b", 2)

draw_poly([(-450, -88), (450, -88), (450, -450), (-450, -450)], "#161c28")
draw_line([(-450, -88), (450, -88)], "#f59e0b", 2)

floor_rows = [-115, -150, -195, -252, -325, -415]
for fy in floor_rows:
  draw_line([(-450, fy), (450, fy)], "#2c374d", 2)

tile_cols = [-360, -240, -120, 0, 120, 240, 360]
for tx in tile_cols:
  draw_line([(tx * 0.62, -88), (tx * 1.45, -450)], "#2c374d", 2)

draw_line([(-420, -170), (-290, -215), (-180, -295), (-60, -365), (90, -445)], "#475569", 3)
draw_line([(-410, -174), (-285, -218), (-175, -298), (-55, -368)], "#94a3b8", 1)
draw_line([(410, -160), (260, -230), (140, -310), (-15, -410)], "#475569", 3)
draw_line([(405, -163), (255, -233), (135, -313)], "#d97706", 1)
draw_line([(-260, -310), (-110, -345), (45, -395), (230, -445)], "#334155", 2)

draw_poly([(-310, -135), (340, -145), (315, -210), (-280, -195)], "#0e1422")
draw_line([(160, -165), (335, -145)], "#1d4ed8", 3)
draw_line([(-295, -135), (-120, -168)], "#1d4ed8", 3)
draw_ellipse_tilted(245, -152, 55, 12, 8, "#38bdf8")

draw_poly(
    [
        (-388, -94),
        (-285, -80),
        (165, -86),
        (385, -132),
        (335, -158),
        (65, -182),
        (-215, -145),
        (-375, -112),
    ],
    "#05070b",
)
draw_poly(
    [
        (-365, -94),
        (-265, -84),
        (145, -90),
        (355, -130),
        (305, -148),
        (55, -168),
        (-195, -138),
    ],
    "#020305",
)

draw_ellipse_tilted(342, -114, 24, 34, -4, "#0d111a", "#334155", 2)

draw_poly(
    [(-415, 76), (-362, 82), (-345, 58), (-398, 52)],
    "#0f172a",
    "#3b82f6",
    2,
)
draw_poly([(-268, 34), (-248, 34), (-268, 86), (-286, 86)], "#1e3a8a", "#60a5fa", 1)
draw_poly([(-195, 42), (-175, 42), (-192, 92), (-212, 92)], "#1e3a8a", "#60a5fa", 1)

draw_poly(
    [
        (-408, 82),
        (-155, 96),
        (-138, 84),
        (-168, 72),
        (-395, 64),
    ],
    "#0d1320",
    "#3b82f6",
    2,
)
draw_line([(-406, 82), (-156, 96)], "#93c5fd", 2)

draw_poly(
    [
        (-176, 98),
        (-112, 102),
        (-102, 72),
        (-146, 54),
        (-182, 74),
    ],
    "#0f172a",
    "#3b82f6",
    2,
)
draw_line([(-175, 97), (-113, 101), (-103, 72)], "#60a5fa", 2)

draw_poly(
    [
        (-368, -78),
        (-362, -25),
        (-332, 18),
        (-268, 44),
        (-192, 48),
        (-155, 18),
        (-185, -62),
        (-312, -88),
    ],
    "#262d38",
    "#475569",
    2,
)
draw_poly(
    [(-366, -54), (-346, -54), (-342, -94), (-372, -92)],
    "#1d4ed8",
    "#60a5fa",
    1,
)

draw_poly(
    [(-162, 68), (-95, 86), (-32, 88), (-78, 68)],
    "#111622",
    "#64748b",
    1,
)
draw_poly(
    [(-248, 44), (-145, 74), (-95, 84), (-165, 52)],
    "#172033",
    "#3b82f6",
    1,
)

body_main = [
    (-262, -86),
    (-248, -32),
    (-212, 18),
    (-145, 58),
    (-52, 82),
    (45, 80),
    (138, 46),
    (255, 24),
    (345, -14),
    (368, -58),
    (332, -88),
    (168, -112),
    (142, -52),
    (95, -24),
    (42, -52),
    (22, -116),
    (-215, -94),
]
draw_poly(body_main, "#1e2530", "#475569", 2)

chameleon_fender = (
    eval_bezier((25, -48), (58, 12), (125, 26), (195, -8), 16)
    + eval_bezier((195, -8), (155, -28), (125, -42), (98, -22), 12)
    + eval_bezier((98, -22), (65, -26), (44, -48), (25, -48), 10)
)
draw_poly(chameleon_fender, "#1f5c53", "#34d399", 1)

fender_crest_highlight = (
    eval_bezier((48, -12), (88, 16), (145, 18), (188, -6), 14)
    + eval_bezier((188, -6), (145, 4), (92, 4), (48, -12), 14)
)
draw_poly(fender_crest_highlight, "#2dd4bf")

weave_xs = [60, 82, 104, 126, 148, 170]
for wx in weave_xs:
  draw_line([(wx, 18), (wx + 42, -24)], "#334155", 1)

draw_poly(
    [(112, 36), (328, -28), (336, -34), (125, 32)],
    "#dc2626",
)
draw_line([(115, 35), (330, -29)], "#f8fafc", 1)
draw_line([(124, 32), (335, -33)], "#3b82f6", 1)

draw_poly([(182, 8), (242, -6), (254, -22), (194, -8)], "#090c12", "#64748b", 1)
draw_line([(195, -2), (244, -14)], "#475569", 2)

windshield_pts = (
    eval_bezier((-35, 76), (35, 76), (95, 58), (132, 34), 14)
    + [(65, 18), (-18, 22), (-68, 48)]
)
draw_poly(windshield_pts, "#0b101a", "#94a3b8", 2)

draw_poly(
    [(-28, 75), (36, 74), (126, 36), (114, 32), (32, 66), (-26, 68)],
    "#b91c1c",
)
draw_poly([(18, 64), (78, 46), (52, 24), (-4, 30)], "#1e3a8a")
draw_poly([(32, 60), (68, 48), (54, 26), (18, 30)], "#7dd3fc")

draw_poly(
    [(-132, 52), (-52, 72), (-18, 28), (-98, 24)],
    "#0f172a",
    "#64748b",
    2,
)
draw_poly([(-92, 26), (-74, 56), (-56, 54), (-66, 26)], "#1e293b")
draw_line([(-124, 50), (-56, 68)], "#93c5fd", 2)

side_cavern = [
    (-218, -42),
    (-142, 16),
    (-35, 18),
    (22, -46),
    (-12, -88),
    (-195, -82),
]
draw_poly(side_cavern, "#080b12", "#2563eb", 2)

draw_poly(
    [(-195, -36), (-125, 8), (-42, 8), (-115, -48), (-188, -56)],
    "#1d4ed8",
    "#60a5fa",
    2,
)
draw_poly(
    [(-184, -38), (-132, -2), (-88, -4), (-142, -44)],
    "#06090f",
)

draw_poly(
    [(-212, -84), (18, -108), (14, -118), (-216, -92)],
    "#1d4ed8",
    "#60a5fa",
    2,
)
draw_poly(
    [(-22, -106), (18, -114), (24, -56), (4, -56)],
    "#1e293b",
    "#60a5fa",
    2,
)
draw_line([(10, -72), (16, -96)], "#cbd5e1", 2)

draw_poly(
    [(158, -116), (368, -96), (398, -76), (362, -68), (162, -102)],
    "#1e3a8a",
    "#60a5fa",
    2,
)
draw_line([(160, -116), (368, -96), (398, -76)], "#93c5fd", 2)

draw_poly(
    [(352, -74), (408, -68), (402, -58), (346, -64)],
    "#18202c",
    "#94a3b8",
    1,
)
draw_line([(342, -52), (364, -56)], "#ef4444", 3)

draw_poly(
    [(152, -46), (222, -58), (216, -68), (148, -56)],
    "#1d4ed8",
    "#93c5fd",
    1,
)
draw_poly(
    [(162, -28), (228, -42), (222, -50), (158, -36)],
    "#111827",
    "#60a5fa",
    1,
)

draw_poly(
    [(184, -14), (276, -34), (258, -46), (176, -26)],
    "#06090f",
    "#94a3b8",
    1,
)
draw_line([(182, -20), (266, -39)], "#e0f2fe", 3)
draw_line([(188, -24), (260, -41)], "#38bdf8", 2)
draw_circle_centered(216, -28, 3, "#ffffff")
draw_circle_centered(238, -33, 3, "#ffffff")

draw_line([(322, -18), (362, -28)], "#e0f2fe", 3)

draw_line([(-46, 20), (-64, 34)], "#0f172a", 3)
draw_poly(
    [(-88, 32), (-48, 32), (-52, 43), (-84, 41)],
    "#1d4ed8",
    "#93c5fd",
    1,
)
draw_poly(
    [(112, 34), (142, 34), (139, 43), (114, 41)],
    "#1d4ed8",
    "#93c5fd",
    1,
)


def draw_perspective_wheel(cx, cy, rx, ry, tilt_deg):
  draw_ellipse_tilted(cx - 4, cy + 3, rx + 7, ry + 6, tilt_deg, "#05070c")
  draw_ellipse_tilted(cx, cy, rx, ry, tilt_deg, "#11151f", "#334155", 2)
  draw_ellipse_tilted(
      cx, cy, rx * 0.78, ry * 0.78, tilt_deg, "#0a0d14", "#64748b", 1
  )

  rim_rx = rx * 0.73
  rim_ry = ry * 0.73
  draw_ellipse_tilted(cx, cy, rim_rx, rim_ry, tilt_deg, "#18202e", "#cbd5e1", 2)

  draw_ellipse_tilted(
      cx - 2,
      cy,
      rim_rx * 0.84,
      rim_ry * 0.84,
      tilt_deg,
      "#475569",
      "#64748b",
      1,
  )
  draw_poly(
      [
          (cx - rim_rx * 0.75, cy + rim_ry * 0.2),
          (cx - rim_rx * 0.35, cy + rim_ry * 0.65),
          (cx - rim_rx * 0.15, cy + rim_ry * 0.45),
          (cx - rim_rx * 0.55, cy + rim_ry * 0.05),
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

      lx1 = rim_rx * 0.26 * math.cos(a1)
      ly1 = rim_ry * 0.26 * math.sin(a1)
      lx2 = rim_rx * 0.95 * math.cos(a2)
      ly2 = rim_ry * 0.95 * math.sin(a2)

      px1 = cx + lx1 * cos_t - ly1 * sin_t
      py1 = cy + lx1 * sin_t + ly1 * cos_t
      px2 = cx + lx2 * cos_t - ly2 * sin_t
      py2 = cy + lx2 * sin_t + ly2 * cos_t

      draw_line([(px1, py1), (px2, py2)], "#e2e8f0", 3)
      draw_line([(px1 + 1, py1), (px2 + 1, py2)], "#94a3b8", 1)

  draw_ellipse_tilted(
      cx, cy, rim_rx * 0.26, rim_ry * 0.26, tilt_deg, "#1d4ed8", "#93c5fd", 2
  )
  draw_ellipse_tilted(cx, cy, rim_rx * 0.12, rim_ry * 0.12, tilt_deg, "#60a5fa")


draw_perspective_wheel(92, -66, 48, 56, -5)
draw_perspective_wheel(-286, -42, 34, 44, -4)

screen.update()
turtle.done()
