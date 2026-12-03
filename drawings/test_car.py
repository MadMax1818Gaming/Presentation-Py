import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#07090e")
screen.title("Apollo Intensa Emozione (IE) - Studio Edition")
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


# Dark architectural concrete studio backdrop & floor reflection
draw_poly([(-450, 450), (450, 450), (450, -112), (-450, -112)], "#080b12")
draw_poly([(-450, -112), (450, -112), (450, -450), (-450, -450)], "#0e131d")
draw_poly([(-450, -112), (450, -112), (450, -172), (-450, -172)], "#141b29")
draw_line([(-450, -112), (450, -112)], "#243045", 2)

# Overhead studio light strip & subtle floor reflection
draw_poly([(-330, 310), (330, 310), (305, 298), (-305, 298)], "#172030")
draw_line([(-300, 302), (300, 302)], "#7dd3fc", 2)
draw_line([(-290, -210), (290, -210)], "#131a26", 4)

# Multi-layer ambient occlusion ground shadow under car
draw_poly([(-425, -112), (420, -112), (402, -132), (-405, -132)], "#05070a")
draw_poly([(-398, -112), (395, -112), (382, -124), (-384, -124)], "#020305")

# Central dorsal spine fin (sharks-fin aero stabilizer)
draw_poly(
    [(62, 74), (138, 72), (242, 48), (275, 24), (175, 34), (92, 56)],
    "#121722",
    "#475569",
    1,
)
draw_line([(65, 74), (138, 72), (242, 48), (275, 24)], "#94a3b8", 2)

# Signature Apollo IE massive multi-element swan-neck rear wing & endplate
draw_poly(
    [(272, 22), (296, 22), (336, 108), (316, 108)],
    "#0f141e",
    "#334155",
    1,
)
# Upper & lower carbon wing airfoils
draw_poly(
    [(264, 114), (402, 134), (412, 122), (384, 108), (268, 102)],
    "#0c1018",
    "#64748b",
    1,
)
draw_poly(
    [(274, 96), (392, 112), (398, 103), (278, 90)],
    "#161e2e",
    "#475569",
    1,
)
# Sculpted carbon endplate with white/cyan aero edge accent
draw_poly(
    [
        (292, 132),
        (414, 146),
        (422, 104),
        (378, 62),
        (332, 68),
        (288, 106),
    ],
    "#0d121b",
    "#475569",
    2,
)
draw_line([(292, 132), (414, 146), (422, 104)], "#e2e8f0", 2)
draw_line([(335, 72), (376, 66), (416, 102)], "#38bdf8", 2)

# Wheel arch curves (Front cx=-254, cy=-58, r=62 | Rear cx=250, cy=-58, r=64)
front_arch = []
for i in range(17):
  ang = math.radians(14 + 152 * (i / 16))
  front_arch.append((-254 + 62 * math.cos(ang), -58 + 62 * math.sin(ang)))

rear_arch = []
for i in range(17):
  ang = math.radians(14 + 152 * (i / 16))
  rear_arch.append((250 + 64 * math.cos(ang), -58 + 64 * math.sin(ang)))

# Sculpted organic hypercar silhouette curves
nose_curve = eval_bezier((-416, -74), (-418, -46), (-384, -26), (-326, -12), 14)
fender_crest = eval_bezier((-326, -12), (-278, 8), (-212, 12), (-168, 6), 14)
cabin_roof = eval_bezier((-168, 6), (-112, 68), (-38, 86), (48, 80), 18)
rear_haunch = eval_bezier((48, 80), (132, 68), (218, 44), (356, 28), 18)
tail_drop = eval_bezier((356, 28), (384, 18), (398, -22), (394, -74), 12)

# Complete main body shell (Exposed Blue-Tinted Carbon / "Purple Dragon" Chameleon Dark Slate)
main_body = (
    nose_curve
    + fender_crest[1:]
    + cabin_roof[1:]
    + rear_haunch[1:]
    + tail_drop[1:]
    + [(372, -88), (312, -88)]
    + rear_arch
    + [(188, -88), (-194, -88)]
    + front_arch
    + [(-314, -88), (-398, -88)]
)
draw_poly(main_body, "#131b2e", "#3b82f6", 2)

# Mid-body metallic iridescent sapphire/violet tonal layer
mid_layer_top = (
    eval_bezier((-404, -56), (-366, -30), (-295, -6), (-220, 4), 16)
    + eval_bezier((-220, 4), (-145, 16), (-85, 64), (25, 74), 16)
    + eval_bezier((25, 74), (125, 62), (215, 38), (352, 22), 16)
)
mid_layer_bot = [
    (384, -56),
    (312, -56),
    (298, -10),
    (250, 6),
    (202, -10),
    (186, -56),
    (-192, -56),
    (-206, -12),
    (-254, 4),
    (-302, -12),
    (-314, -56),
    (-398, -56),
]
draw_poly(mid_layer_top + mid_layer_bot, "#1e2c4a")

# Specular studio light reflection bands along muscular front & rear fenders
front_fender_shine = (
    eval_bezier((-355, -24), (-302, -2), (-248, 9), (-192, 4), 14)
    + eval_bezier((-192, 4), (-248, 1), (-300, -10), (-352, -30), 14)
)
draw_poly(front_fender_shine, "#3b82f6")

rear_fender_shine = (
    eval_bezier((95, 56), (175, 46), (255, 36), (346, 25), 14)
    + eval_bezier((346, 20), (254, 28), (174, 37), (95, 47), 14)
)
draw_poly(rear_fender_shine, "#3b82f6")

# Razor-sharp studio rim highlights along upper body creases
draw_line(
    eval_bezier((-378, -28), (-308, -2), (-246, 10), (-175, 5), 16),
    "#93c5fd",
    2,
)
draw_line(
    eval_bezier((-162, 10), (-106, 66), (-36, 84), (48, 79), 16),
    "#e0f2fe",
    2,
)
draw_line(
    eval_bezier((52, 79), (138, 66), (222, 42), (354, 27), 16),
    "#93c5fd",
    2,
)

# Teardrop fighter-jet glasshouse canopy
canopy_pts = (
    eval_bezier((-164, 8), (-106, 64), (-36, 80), (44, 75), 16)
    + [(98, 52), (118, 22), (35, 14), (-128, 6)]
)
draw_poly(canopy_pts, "#070a10", "#64748b", 2)

# Visible racing cockpit interior (carbon bucket seat, roll cage & red harness)
draw_poly([(-28, 11), (-14, 52), (6, 54), (12, 13)], "#18202c", "#334155", 1)
draw_line([(-10, 48), (-2, 22)], "#ef4444", 3)
draw_line([(16, 14), (36, 68), (88, 48)], "#475569", 3)

# Curved windshield & side window studio glare reflections
draw_poly([(-144, 10), (-96, 56), (-64, 68), (-108, 12)], "#1d4ed8")
draw_poly([(-126, 11), (-86, 54), (-72, 60), (-108, 12)], "#7dd3fc")
draw_poly([(-42, 13), (-16, 66), (-2, 68), (-24, 14)], "#38bdf8")

# Roof air snorkel intake scoop
draw_poly(
    [(22, 78), (68, 76), (92, 62), (48, 64)],
    "#0b0f17",
    "#94a3b8",
    1,
)

# Extreme sculpted butterfly-door air channel & massive side intake cavern
door_cavern = [
    (-145, -14),
    (-72, 4),
    (52, 12),
    (158, 24),
    (184, -28),
    (138, -68),
    (-112, -68),
    (-162, -36),
]
draw_poly(door_cavern, "#090d16", "#2563eb", 2)

# Inner body-colored aero blade bridge spanning across the side intake
aero_blade = [
    (-128, -22),
    (48, -6),
    (168, 14),
    (176, -6),
    (56, -24),
    (-118, -38),
]
draw_poly(aero_blade, "#1e3a8a", "#60a5fa", 1)
draw_line([(-124, -23), (48, -7), (168, 13)], "#bfdbfe", 2)

# Deep carbon-fiber radiator tunnel & horizontal louver vanes inside intake
draw_poly([(76, -12), (164, 4), (178, -42), (104, -52)], "#05070b", "#334155", 1)
for vy in [-16, -26, -36]:
  draw_line([(88, vy), (168, vy + 10)], "#475569", 2)

# Front fender trailing gill vents (4 angled aero louvers behind front wheel)
gill_x_positions = [-182, -172, -162, -152]
for gx in gill_x_positions:
  draw_line([(gx, -14), (gx + 14, -44)], "#05070b", 3)
  draw_line([(gx + 2, -14), (gx + 16, -44)], "#60a5fa", 1)

# Aggressive multi-tier carbon front splitter, dual dive-plane canards & side bargeboards
# Main lower carbon splitter blade
draw_poly(
    [(-432, -88), (-318, -88), (-318, -98), (-424, -98)],
    "#0b0f17",
    "#475569",
    1,
)
draw_line([(-430, -88), (-320, -88)], "#e2e8f0", 2)

# Twin stacked front carbon canards (dive planes)
draw_poly(
    [(-414, -54), (-366, -62), (-370, -69), (-418, -61)],
    "#0f1522",
    "#94a3b8",
    1,
)
draw_poly(
    [(-404, -38), (-362, -46), (-365, -52), (-408, -44)],
    "#0f1522",
    "#64748b",
    1,
)

# Side carbon-fiber aerodynamic bargeboard & vertical winglet fin
draw_poly(
    [(-192, -78), (188, -78), (184, -94), (-188, -94)],
    "#0b0f17",
    "#334155",
    1,
)
draw_line([(-190, -78), (186, -78)], "#38bdf8", 2)
# Vertical bargeboard aero fin ahead of rear wheel
draw_poly(
    [(154, -88), (182, -88), (188, -46), (172, -46)],
    "#0f1522",
    "#94a3b8",
    1,
)

# Extreme F1-style rear carbon diffuser & vertical strake blades
draw_poly(
    [(314, -76), (402, -76), (416, -102), (318, -104)],
    "#080b11",
    "#475569",
    1,
)
diffuser_strakes = [328, 348, 368, 388]
for sx in diffuser_strakes:
  draw_line([(sx, -82), (sx + 10, -106)], "#64748b", 3)

# Signature Apollo IE triple-pipe hexagonal exhaust exit (upswept titanium)
draw_poly(
    [(384, -58), (414, -52), (418, -68), (386, -72)],
    "#334155",
    "#e2e8f0",
    1,
)
draw_line([(388, -62), (414, -57)], "#38bdf8", 2)

# Sharp predatory LED DRL headlight blade & projector lenses
draw_poly(
    [(-386, -34), (-312, -16), (-326, -34), (-390, -45)],
    "#06090f",
    "#94a3b8",
    1,
)
draw_line([(-384, -39), (-322, -23)], "#e0f2fe", 3)
draw_line([(-380, -42), (-326, -28)], "#38bdf8", 2)
draw_circle_centered(-342, -29, 3, "#ffffff")
draw_circle_centered(-360, -34, 2, "#ffffff")

#Floating blade-style LED taillight & rear vent mesh

draw_poly(
[(362, 22), (396, 8), (392, -6), (354, 8)],
"#991b1b",
"#fca5a5",
1,
)
draw_line([(364, 15), (392, 2)], "#fef08a", 2)

#Sculpted stalk-mounted carbon side mirror

draw_line([(-108, 6), (-124, 22)], "#0f172a", 3)
draw_poly(
[(-140, 21), (-110, 21), (-113, 31), (-137, 29)],
"#1e3a8a",
"#93c5fd",
1,
)
def draw_apollo_wheel(cx, cy, r_outer, is_front):

#Deep dark wheel arch cavity

draw_circle_centered(cx, cy, r_outer + 6, "#040609")

#Pirelli P Zero Trofeo R track tire sidewall & shoulder highlight

draw_circle_centered(cx, cy, r_outer, "#10141c", "#263042", 2)
draw_arc_ring(cx, cy, r_outer - 4, 30, 150, "#334155", 2)
draw_circle_centered(cx, cy, r_outer - 13, "#090c12", "#475569", 1)

#Forged motorsport wheel outer lip

r_rim = r_outer - 16
draw_circle_centered(cx, cy, r_rim, "#141a26", "#94a3b8", 2)

#Massive slotted carbon-ceramic brake rotor

r_rotor = r_rim - 7
draw_circle_centered(cx, cy, r_rotor, "#475569", "#64748b", 1)
draw_circle_centered(cx, cy, r_rotor - 7, "#334155")
for d_ang in range(0, 360, 24):
rad = math.radians(d_ang)
draw_line(
[
(cx + (r_rotor - 6) * math.cos(rad), cy + (r_rotor - 6) * math.sin(rad)),
(
cx + (r_rotor - 1) * math.cos(rad + 0.08),
cy + (r_rotor - 1) * math.sin(rad + 0.08),
),
],
"#1e293b",
1,
)

#Brembo racing brake caliper (Anodized Blue / Gold accent)

if is_front:
caliper_pts = [
(cx + 12, cy + 25),
(cx + 27, cy + 10),
(cx + 19, cy + 2),
(cx + 6, cy + 17),
]
else:
caliper_pts = [
(cx - 27, cy + 10),
(cx - 12, cy + 25),
(cx - 6, cy + 17),
(cx - 19, cy + 2),
]
draw_poly(caliper_pts, "#2563eb", "#93c5fd", 1)

#Intricate 5-twin-spoke Y-pattern forged motorsport wheel

for i in range(5):
base_deg = i * 72 + 18
for offset_deg in [-13, 13]:
ang = math.radians(base_deg + offset_deg)
ang_in = math.radians(base_deg + offset_deg * 0.55)
p1 = (cx + 10 * math.cos(ang_in - 0.14), cy + 10 * math.sin(ang_in - 0.14))
p2 = (cx + (r_rim - 2) * math.cos(ang - 0.06), cy + (r_rim - 2) * math.sin(ang - 0.06))
p3 = (cx + (r_rim - 2) * math.cos(ang + 0.06), cy + (r_rim - 2) * math.sin(ang + 0.06))
p4 = (cx + 10 * math.cos(ang_in + 0.14), cy + 10 * math.sin(ang_in + 0.14))
draw_poly([p1, p2, p3, p4], "#0d121c", "#cbd5e1", 1)

#Motorsport center-lock nut & Apollo emblem

draw_circle_centered(cx, cy, 10, "#1e293b", "#e2e8f0", 2)
draw_circle_centered(cx, cy, 5, "#38bdf8", "#e0f2fe", 1)

#Draw staggered front (20") and rear (21") wheels

draw_apollo_wheel(-254, -58, 55, True)
draw_apollo_wheel(250, -58, 58, False)
screen.update()
turtle.done()
