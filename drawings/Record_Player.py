import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#12161f")
screen.title("Record Player")
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


def draw_rect(x, y, w, h, fill_col, line_col="", line_w=2):
  t.penup()
  t.goto(x, y)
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
  for _ in range(2):
    t.forward(w)
    t.left(90)
    t.forward(h)
    t.left(90)
  t.end_fill()
  t.penup()


def draw_circle_centered(cx, cy, r, fill_col, line_col="", line_w=2):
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
  steps = 40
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


def draw_poly(points, fill_col, line_col="", line_w=2):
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


# Shadow under plinth
draw_rect(-355, -245, 730, 480, "#090b10")

# Wooden plinth (outer case)
draw_rect(-370, -230, 740, 480, "#8c4a27", "#c97a4b", 4)

# Inner wooden grain accents
for offset_y in [-190, -110, -20, 75, 165, 220]:
  t.penup()
  t.goto(-360, offset_y)
  t.pencolor("#733b1d")
  t.pensize(2)
  t.pendown()
  t.forward(720)
  t.penup()

# Brushed metal top deck
draw_rect(-340, -200, 680, 420, "#252b38", "#485266", 3)

# Corner screws
for sx, sy in [(-322, -182), (322, -182), (-322, 202), (322, 202)]:
  draw_circle_centered(sx, sy, 7, "#647087", "#9ba7bd", 1)
  t.penup()
  t.goto(sx - 4, sy)
  t.pencolor("#1c2029")
  t.pensize(2)
  t.pendown()
  t.goto(sx + 4, sy)
  t.penup()

# Platter mat & silver rim
platter_x = -85
platter_y = 10
draw_circle_centered(platter_x, platter_y, 188, "#9aa5b8", "#d7e0f0", 3)
draw_circle_centered(platter_x, platter_y, 180, "#14171f")

# Vinyl record
draw_circle_centered(platter_x, platter_y, 172, "#0d0f14", "#2e3545", 2)

# Record grooves
groove_radii = [76, 92, 108, 124, 140, 156]
for radius in groove_radii:
  draw_arc_ring(platter_x, platter_y, radius, 0, 360, "#1f2430", 1)

# Light reflection arcs on vinyl
shine_radii = [88, 118, 148]
for radius in shine_radii:
  draw_arc_ring(platter_x, platter_y, radius, 28, 65, "#465169", 3)
  draw_arc_ring(platter_x, platter_y, radius, 208, 245, "#465169", 3)

# Record center label
draw_circle_centered(platter_x, platter_y, 58, "#e85d3f", "#ffd166", 3)
draw_circle_centered(platter_x, platter_y, 44, "#f4a261")
draw_circle_centered(platter_x, platter_y, 20, "#1f2430")

# Center spindle
draw_circle_centered(platter_x, platter_y, 7, "#e2e8f0", "#64748b", 2)

# Power toggle switch & LED indicator (bottom left)
draw_rect(-315, -165, 58, 34, "#181c24", "#475569", 2)
draw_circle_centered(-298, -148, 6, "#22c55e", "#86efac", 1)
draw_rect(-282, -158, 16, 20, "#cbd5e1", "#64748b", 1)

# Speed selector buttons (33 / 45 RPM)
draw_rect(-315, -115, 26, 26, "#334155", "#94a3b8", 2)
draw_rect(-283, -115, 26, 26, "#1e293b", "#64748b", 2)

# Pitch slider (right side)
draw_rect(285, -155, 28, 150, "#181c24", "#475569", 2)
t.penup()
t.goto(299, -140)
t.pencolor("#090b10")
t.pensize(4)
t.pendown()
t.goto(299, -20)
t.penup()
# Slider knob
draw_rect(287, -88, 24, 16, "#e2e8f0", "#475569", 2)

# Tonearm base assembly (top right)
base_x = 225
base_y = 135
draw_circle_centered(base_x, base_y, 44, "#181c24", "#64748b", 3)
draw_circle_centered(base_x, base_y, 30, "#475569", "#94a3b8", 2)

# Counterweight behind pivot
draw_poly(
    [(236, 168), (256, 154), (242, 134), (222, 148)],
    "#94a3b8",
    "#cbd5e1",
    2,
)

# Tonearm shaft
arm_start_x = 222
arm_start_y = 132
arm_elbow_x = 128
arm_elbow_y = -25
headshell_x = 82
headshell_y = -62

t.penup()
t.goto(arm_start_x, arm_start_y)
t.pencolor("#cbd5e1")
t.pensize(8)
t.pendown()
t.goto(arm_elbow_x, arm_elbow_y)
t.goto(headshell_x, headshell_y)
t.penup()

# Highlight line on tonearm
t.goto(arm_start_x - 2, arm_start_y + 1)
t.pencolor("#f8fafc")
t.pensize(2)
t.pendown()
t.goto(arm_elbow_x - 2, arm_elbow_y + 1)
t.goto(headshell_x - 1, headshell_y + 2)
t.penup()

# Pivot cap
draw_circle_centered(base_x, base_y, 14, "#cbd5e1", "#334155", 2)

# Headshell & cartridge resting on record groove
draw_poly(
    [(92, -52), (74, -68), (52, -50), (70, -34)],
    "#1e293b",
    "#94a3b8",
    2,
)
# Red cartridge accent
draw_poly(
    [(70, -56), (58, -66), (48, -56), (60, -46)],
    "#ef4444",
    "#fca5a5",
    1,
)

# Volume / cueing knob (bottom right)
draw_circle_centered(215, -135, 26, "#334155", "#94a3b8", 3)
draw_circle_centered(215, -135, 18, "#cbd5e1", "#64748b", 2)
t.penup()
t.goto(215, -135)
t.pencolor("#1e293b")
t.pensize(3)
t.pendown()
t.goto(225, -123)
t.penup()

# Floating musical notes
notes = [(-255, 165, "#38bdf8"), (-205, 205, "#fbbf24")]
for nx, ny, ncol in notes:
  draw_circle_centered(nx, ny, 8, ncol)
  t.penup()
  t.goto(nx + 6, ny)
  t.pencolor(ncol)
  t.pensize(4)
  t.pendown()
  t.goto(nx + 6, ny + 32)
  t.goto(nx + 18, ny + 26)
  t.penup()

screen.update()
turtle.done()
