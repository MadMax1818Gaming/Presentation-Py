import math
import turtle

screen = turtle.Screen()
screen.setup(900, 900)
screen.bgcolor("#0b0e14")
screen.title("Realistic 3D Chess Board")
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


# Perspective projection helper for board coordinates (col 0..8, row 0..8)
# row 0 = bottom (White side), row 8 = top (Black side)
def board_pt(col, row):
  u = col / 8.0
  v = row / 8.0
  y_bot = -215.0
  y_top = 145.0
  y = y_bot + (y_top - y_bot) * (v**0.86)
  half_w_bot = 310.0
  half_w_top = 185.0
  half_w = half_w_bot + (half_w_top - half_w_bot) * (v**0.86)
  x = -half_w + 2.0 * half_w * u
  return (x, y)


# Studio table surface & vignette lighting
draw_poly([(-450, 450), (450, 450), (450, -450), (-450, -450)], "#0a0d12")
draw_poly([(-450, 120), (450, 120), (450, -450), (-450, -450)], "#10151f")
draw_line([(-450, 120), (450, 120)], "#1e293b", 2)

# Ambient soft shadow under the wooden chess cabinet
draw_poly(
    [(-385, -245), (385, -245), (365, -278), (-365, -278)],
    "#040508",
)
draw_poly(
    [(-368, -245), (368, -245), (352, -266), (-352, -266)],
    "#020305",
)

# Outer mahogany wooden frame (3D beveled top, front thickness, and side walls)
f_bl = (-358, -242)
f_br = (358, -242)
f_tr = (216, 166)
f_tl = (-216, 166)

# Front wooden thickness face
draw_poly(
    [f_bl, f_br, (358, -268), (-358, -268)],
    "#3d1c0e",
    "#5c2c16",
    2,
)
# Front brass inlay trim strip
draw_line([(-350, -254), (350, -254)], "#d97706", 2)

# Top wooden border surface
draw_poly([f_bl, f_br, f_tr, f_tl], "#5c2a14", "#8c4523", 2)

# Wood grain highlights on frame
draw_line([(-342, -234), (342, -234)], "#78381b", 2)
draw_line([(-208, 159), (208, 159)], "#78381b", 2)
draw_line([(-348, -236), (-210, 161)], "#78381b", 2)
draw_line([(348, -236), (210, 161)], "#451e0d", 2)

# Recessed gold/brass border framing the 64 squares
b_bl = board_pt(0, 0)
b_br = board_pt(8, 0)
b_tr = board_pt(8, 8)
b_tl = board_pt(0, 8)
draw_poly(
    [
        (b_bl[0] - 6, b_bl[1] - 5),
        (b_br[0] + 6, b_br[1] - 5),
        (b_tr[0] + 4, b_tr[1] + 4),
        (b_tl[0] - 4, b_tl[1] + 4),
    ],
    "#b45309",
    "#f59e0b",
    2,
)

# Draw the 64 perspective-warped squares (Maple & Walnut tones)
for r in range(8):
  for c in range(8):
    p1 = board_pt(c, r)
    p2 = board_pt(c + 1, r)
    p3 = board_pt(c + 1, r + 1)
    p4 = board_pt(c, r + 1)
    is_light = (r + c) % 2 == 1
    if is_light:
      fill_c = "#ebd5b3"
      edge_c = "#d6bc94"
    else:
      fill_c = "#5e331e"
      edge_c = "#472515"
    draw_poly([p1, p2, p3, p4], fill_c, edge_c, 1)

    # Subtle wood grain streak inside each square
    mid_y1 = (p1[1] + p4[1]) * 0.5
    mid_y2 = (p2[1] + p3[1]) * 0.5
    g_col = "#dfc49b" if is_light else "#4f2a18"
    draw_line(
        [
            (p1[0] + (p4[0] - p1[0]) * 0.5 + 3, mid_y1),
            (p2[0] + (p3[0] - p2[0]) * 0.5 - 3, mid_y2),
        ],
        g_col,
        1,
    )


# Realistic 3D-shaded Chess Piece renderer
def draw_piece(col, row, p_type, is_white):
  p_bl = board_pt(col, row)
  p_br = board_pt(col + 1, row)
  p_tr = board_pt(col + 1, row + 1)
  p_tl = board_pt(col, row + 1)

  cx = (p_bl[0] + p_br[0] + p_tr[0] + p_tl[0]) * 0.25
  cy = (p_bl[1] + p_br[1] + p_tr[1] + p_tl[1]) * 0.25 - 3.0
  sq_w = p_br[0] - p_bl[0]
  scale = sq_w / 74.0

  if is_white:
    c_dark = "#b89f7d"
    c_mid = "#e6d5b8"
    c_light = "#fffaf0"
    c_rim = "#8c7355"
    c_felt = "#15803d"
  else:
    c_dark = "#11161f"
    c_mid = "#263040"
    c_light = "#64748b"
    c_rim = "#090c10"
    c_felt = "#991b1b"

  # Cast shadow on the board diagonally back-right
  sh_pts = [
      (cx - 16 * scale, cy - 3 * scale),
      (cx + 28 * scale, cy + 8 * scale),
      (cx + 36 * scale, cy + 16 * scale),
      (cx + 10 * scale, cy + 14 * scale),
  ]
  draw_poly(sh_pts, "#2b180e")

  # Green/Red baize felt pad & wide turned wooden base
  draw_poly(
      [
          (cx - 21 * scale, cy - 4 * scale),
          (cx + 21 * scale, cy - 4 * scale),
          (cx + 19 * scale, cy + 2 * scale),
          (cx - 19 * scale, cy + 2 * scale),
      ],
      c_felt,
  )
  draw_poly(
      [
          (cx - 20 * scale, cy - 1 * scale),
          (cx + 20 * scale, cy - 1 * scale),
          (cx + 16 * scale, cy + 8 * scale),
          (cx - 16 * scale, cy + 8 * scale),
      ],
      c_mid,
      c_rim,
      1,
  )
  # Base left specular highlight & right shadow
  draw_poly(
      [
          (cx - 17 * scale, cy),
          (cx - 5 * scale, cy),
          (cx - 4 * scale, cy + 7 * scale),
          (cx - 14 * scale, cy + 7 * scale),
      ],
      c_light,
  )
  draw_poly(
      [
          (cx + 7 * scale, cy),
          (cx + 19 * scale, cy),
          (cx + 15 * scale, cy + 7 * scale),
          (cx + 6 * scale, cy + 7 * scale),
      ],
      c_dark,
  )

  # Lower stepped pedestal ring
  draw_poly(
      [
          (cx - 15 * scale, cy + 8 * scale),
          (cx + 15 * scale, cy + 8 * scale),
          (cx + 12 * scale, cy + 14 * scale),
          (cx - 12 * scale, cy + 14 * scale),
      ],
      c_mid,
      c_rim,
      1,
  )

  if p_type == "P":
    # Pawn tapered body
    draw_poly(
        [
            (cx - 11 * scale, cy + 14 * scale),
            (cx + 11 * scale, cy + 14 * scale),
            (cx + 6 * scale, cy + 34 * scale),
            (cx - 6 * scale, cy + 34 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_poly(
        [
            (cx - 9 * scale, cy + 15 * scale),
            (cx - 2 * scale, cy + 15 * scale),
            (cx - 1 * scale, cy + 33 * scale),
            (cx - 5 * scale, cy + 33 * scale),
        ],
        c_light,
    )
    # Collar & spherical head
    draw_poly(
        [
            (cx - 9 * scale, cy + 34 * scale),
            (cx + 9 * scale, cy + 34 * scale),
            (cx + 8 * scale, cy + 38 * scale),
            (cx - 8 * scale, cy + 38 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_circle_centered(cx, cy + 46 * scale, 9 * scale, c_mid, c_rim, 1)
    draw_circle_centered(cx - 3 * scale, cy + 48 * scale, 3 * scale, c_light)

  elif p_type == "R":
    # Rook heavy tower column
    draw_poly(
        [
            (cx - 12 * scale, cy + 14 * scale),
            (cx + 12 * scale, cy + 14 * scale),
            (cx + 9 * scale, cy + 44 * scale),
            (cx - 9 * scale, cy + 44 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_poly(
        [
            (cx - 10 * scale, cy + 15 * scale),
            (cx - 3 * scale, cy + 15 * scale),
            (cx - 2 * scale, cy + 43 * scale),
            (cx - 7 * scale, cy + 43 * scale),
        ],
        c_light,
    )
    # Crenellated battlements
    draw_poly(
        [
            (cx - 13 * scale, cy + 44 * scale),
            (cx + 13 * scale, cy + 44 * scale),
            (cx + 13 * scale, cy + 56 * scale),
            (cx + 7 * scale, cy + 56 * scale),
            (cx + 7 * scale, cy + 51 * scale),
            (cx + 3 * scale, cy + 51 * scale),
            (cx + 3 * scale, cy + 56 * scale),
            (cx - 3 * scale, cy + 56 * scale),
            (cx - 3 * scale, cy + 51 * scale),
            (cx - 7 * scale, cy + 51 * scale),
            (cx - 7 * scale, cy + 56 * scale),
            (cx - 13 * scale, cy + 56 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )

  elif p_type == "N":
    # Knight sculpted horse head & mane
    knight_pts = [
        (cx - 12 * scale, cy + 14 * scale),
        (cx + 12 * scale, cy + 14 * scale),
        (cx + 11 * scale, cy + 32 * scale),
        (cx + 6 * scale, cy + 48 * scale),
        (cx - 1 * scale, cy + 60 * scale),
        (cx - 5 * scale, cy + 54 * scale),
        (cx - 15 * scale, cy + 45 * scale),
        (cx - 13 * scale, cy + 38 * scale),
        (cx - 3 * scale, cy + 39 * scale),
        (cx - 7 * scale, cy + 25 * scale),
    ]
    draw_poly(knight_pts, c_mid, c_rim, 1)
    # Mane & chest highlight
    draw_poly(
        [
            (cx + 8 * scale, cy + 16 * scale),
            (cx + 11 * scale, cy + 31 * scale),
            (cx + 5 * scale, cy + 47 * scale),
            (cx + 2 * scale, cy + 46 * scale),
            (cx + 5 * scale, cy + 29 * scale),
        ],
        c_dark,
    )
    draw_line(
        [
            (cx - 13 * scale, cy + 44 * scale),
            (cx - 4 * scale, cy + 53 * scale),
            (cx - 1 * scale, cy + 58 * scale),
        ],
        c_light,
        2,
    )

  elif p_type == "B":
    # Bishop slender stem & mitered head
    draw_poly(
        [
            (cx - 11 * scale, cy + 14 * scale),
            (cx + 11 * scale, cy + 14 * scale),
            (cx + 6 * scale, cy + 42 * scale),
            (cx - 6 * scale, cy + 42 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_poly(
        [
            (cx - 9 * scale, cy + 42 * scale),
            (cx + 9 * scale, cy + 42 * scale),
            (cx + 9 * scale, cy + 46 * scale),
            (cx - 9 * scale, cy + 46 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_poly(
        [
            (cx - 8 * scale, cy + 46 * scale),
            (cx + 8 * scale, cy + 46 * scale),
            (cx + 9 * scale, cy + 56 * scale),
            (cx, cy + 66 * scale),
            (cx - 9 * scale, cy + 56 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    # Miter diagonal slit & finial tip
    draw_line(
        [(cx + 2 * scale, cy + 52 * scale), (cx + 7 * scale, cy + 58 * scale)],
        c_rim,
        2,
    )
    draw_circle_centered(cx, cy + 68 * scale, 3 * scale, c_light, c_rim, 1)

  elif p_type == "Q":
    # Queen tall regal stem & spiked coronet
    draw_poly(
        [
            (cx - 12 * scale, cy + 14 * scale),
            (cx + 12 * scale, cy + 14 * scale),
            (cx + 6 * scale, cy + 52 * scale),
            (cx - 6 * scale, cy + 52 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_poly(
        [
            (cx - 9 * scale, cy + 15 * scale),
            (cx - 2 * scale, cy + 15 * scale),
            (cx - 1 * scale, cy + 51 * scale),
            (cx - 5 * scale, cy + 51 * scale),
        ],
        c_light,
    )
    draw_poly(
        [
            (cx - 10 * scale, cy + 52 * scale),
            (cx + 10 * scale, cy + 52 * scale),
            (cx + 12 * scale, cy + 65 * scale),
            (cx + 6 * scale, cy + 59 * scale),
            (cx, cy + 67 * scale),
            (cx - 6 * scale, cy + 59 * scale),
            (cx - 12 * scale, cy + 65 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_circle_centered(cx, cy + 69 * scale, 3 * scale, c_light, c_rim, 1)

  elif p_type == "K":
    # King tall commanding body & cross finial
    draw_poly(
        [
            (cx - 13 * scale, cy + 14 * scale),
            (cx + 13 * scale, cy + 14 * scale),
            (cx + 7 * scale, cy + 56 * scale),
            (cx - 7 * scale, cy + 56 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    draw_poly(
        [
            (cx - 10 * scale, cy + 15 * scale),
            (cx - 3 * scale, cy + 15 * scale),
            (cx - 2 * scale, cy + 55 * scale),
            (cx - 6 * scale, cy + 55 * scale),
        ],
        c_light,
    )
    draw_poly(
        [
            (cx - 11 * scale, cy + 56 * scale),
            (cx + 11 * scale, cy + 56 * scale),
            (cx + 9 * scale, cy + 66 * scale),
            (cx - 9 * scale, cy + 66 * scale),
        ],
        c_mid,
        c_rim,
        1,
    )
    # Royal cross on top
    draw_line(
        [(cx, cy + 66 * scale), (cx, cy + 79 * scale)],
        c_light,
        3,
    )
    draw_line(
        [(cx - 5 * scale, cy + 74 * scale), (cx + 5 * scale, cy + 74 * scale)],
        c_light,
        3,
    )


# Render pieces back-to-front (row 7 down to row 0) for accurate 3D overlap
# Classic Italian Game opening position for natural visual realism
pieces_layout = [
    (0, 7, "R", False),
    (2, 7, "B", False),
    (3, 7, "Q", False),
    (4, 7, "K", False),
    (5, 7, "B", False),
    (6, 7, "N", False),
    (7, 7, "R", False),
    (0, 6, "P", False),
    (1, 6, "P", False),
    (2, 6, "P", False),
    (3, 6, "P", False),
    (5, 6, "P", False),
    (6, 6, "P", False),
    (7, 6, "P", False),
    (2, 5, "N", False),
    (4, 4, "P", False),
    (2, 3, "B", True),
    (4, 3, "P", True),
    (5, 2, "N", True),
    (0, 1, "P", True),
    (1, 1, "P", True),
    (2, 1, "P", True),
    (3, 1, "P", True),
    (5, 1, "P", True),
    (6, 1, "P", True),
    (7, 1, "P", True),
    (0, 0, "R", True),
    (1, 0, "N", True),
    (2, 0, "B", True),
    (3, 0, "Q", True),
    (4, 0, "K", True),
    (7, 0, "R", True),
]

for col_idx, row_idx, piece_code, white_side in pieces_layout:
  draw_piece(col_idx, row_idx, piece_code, white_side)

# Captured pieces resting on the dark wooden table beside the board
draw_circle_centered(392, -165, 11, "#e6d5b8", "#8c7355", 2)
draw_circle_centered(389, -163, 4, "#fffaf0")
draw_circle_centered(-398, -110, 10, "#263040", "#090c10", 2)
draw_circle_centered(-400, -108, 3, "#64748b")

screen.update()
turtle.done()
