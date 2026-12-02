import math
import turtle

# --- Screen Setup ---
screen = turtle.Screen()
screen.setup(width=850, height=850)
screen.bgcolor("#121316")
screen.title("Realistic 3D Rubik's Cube - Turtle & Math")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# --- 3D Projection & Lighting Constants ---
FOV = 650  # Field of view for perspective projection
CAMERA_DIST = 7.5  # Distance from camera to cube center
ANGLE_X = math.radians(28)  # Tilt downward
ANGLE_Y = math.radians(-38)  # Rotate horizontally
ANGLE_Z = math.radians(8)  # Slight dynamic roll

# Directional light vector (top-front-left)
LIGHT_DIR = (0.45, 0.75, -0.48)
L_MAG = math.sqrt(sum(c * c for c in LIGHT_DIR))
LIGHT_DIR = tuple(c / L_MAG for c in LIGHT_DIR)

# Realistic Sticker Base Colors (RGB tuples)
PALETTE = {
    "U": (245, 245, 242),  # White (Top)
    "D": (255, 213, 0),  # Yellow (Bottom)
    "F": (196, 30, 58),  # Red (Front)
    "B": (255, 88, 0),  # Orange (Back)
    "L": (0, 158, 96),  # Green (Left)
    "R": (0, 81, 186),  # Blue (Right)
    "CORE": (22, 23, 26),  # Matte black ABS plastic body
}

# Scrambled pattern for visual interest (3x3 per visible face)
STICKER_COLORS = {
    "U": [
        ["U", "R", "F"],
        ["L", "U", "U"],
        ["B", "D", "R"],
    ],  # Top (+Y)
    "F": [
        ["F", "U", "L"],
        ["R", "F", "B"],
        ["D", "F", "U"],
    ],  # Front (-Z)
    "R": [
        ["R", "B", "U"],
        ["F", "R", "D"],
        ["L", "U", "R"],
    ],  # Right (+X)
}


def rotate_3d(x, y, z):
    """Apply 3D Euler rotation matrices (X, Y, Z) to a point or normal."""
    # Rotate around X
    y1 = y * math.cos(ANGLE_X) - z * math.sin(ANGLE_X)
    z1 = y * math.sin(ANGLE_X) + z * math.cos(ANGLE_X)
    x1 = x

    # Rotate around Y
    x2 = x1 * math.cos(ANGLE_Y) + z1 * math.sin(ANGLE_Y)
    z2 = -x1 * math.sin(ANGLE_Y) + z1 * math.cos(ANGLE_Y)
    y2 = y1

    # Rotate around Z
    x3 = x2 * math.cos(ANGLE_Z) - y2 * math.sin(ANGLE_Z)
    y3 = x2 * math.sin(ANGLE_Z) + y2 * math.cos(ANGLE_Z)
    z3 = z2

    return x3, y3, z3


def project(x, y, z):
    """Project 3D coordinates onto 2D screen with perspective."""
    rx, ry, rz = rotate_3d(x, y, z)
    factor = FOV / (CAMERA_DIST + rz)
    return rx * factor, ry * factor, rz


def shade_color(rgb, normal, is_plastic=False):
    """Calculate realistic directional lighting & ambient occlusion."""
    nx, ny, nz = rotate_3d(*normal)
    # Dot product between rotated surface normal and light vector
    dot = nx * LIGHT_DIR[0] + ny * LIGHT_DIR[1] + nz * LIGHT_DIR[2]
    intensity = max(0.0, dot)

    ambient = 0.52 if not is_plastic else 0.35
    diffuse = 0.48 if not is_plastic else 0.65
    brightness = min(1.08, ambient + diffuse * intensity)

    r = min(255, int(rgb[0] * brightness))
    g = min(255, int(rgb[1] * brightness))
    b = min(255, int(rgb[2] * brightness))
    return f"#{r:02x}{g:02x}{b:02x}"


def blend_with_white(hex_col, amount=0.35):
    """Lighten a hex color for glossy sticker edge highlights."""
    r = int(hex_col[1:3], 16)
    g = int(hex_col[3:5], 16)
    b = int(hex_col[5:7], 16)
    r = int(r + (255 - r) * amount)
    g = int(g + (255 - g) * amount)
    b = int(b + (255 - b) * amount)
    return f"#{r:02x}{g:02x}{b:02x}"


def draw_poly(pts_2d, fill_col, border_col=None, pen_size=1):
    """Draw a filled 2D polygon from projected vertices."""
    t.penup()
    t.goto(pts_2d[0][0], pts_2d[0][1])
    t.color(border_col if border_col else fill_col, fill_col)
    t.pensize(pen_size)
    t.pendown()
    t.begin_fill()
    for px, py in pts_2d[1:]:
        t.goto(px, py)
    t.goto(pts_2d[0][0], pts_2d[0][1])
    t.end_fill()


def make_rounded_sticker_pts(center_3d, u_axis, v_axis, half_size, radius, steps=4):
    """Generate 3D perimeter points for a square sticker with rounded corners."""
    pts = []
    # Four corner centers
    corners = [
        (half_size - radius, half_size - radius, 0, 90),
        (-half_size + radius, half_size - radius, 90, 180),
        (-half_size + radius, -half_size + radius, 180, 270),
        (half_size - radius, -half_size + radius, 270, 360),
    ]
    for cu, cv, start_ang, end_ang in corners:
        for i in range(steps + 1):
            ang = math.radians(start_ang + (end_ang - start_ang) * (i / steps))
            u = cu + radius * math.cos(ang)
            v = cv + radius * math.sin(ang)
            px = center_3d[0] + u * u_axis[0] + v * v_axis[0]
            py = center_3d[1] + u * u_axis[1] + v * v_axis[1]
            pz = center_3d[2] + u * u_axis[2] + v * v_axis[2]
            pts.append((px, py, pz))
    return pts


def draw_rubiks_cube():
    # 1. Soft drop shadow beneath the floating cube
    for i in range(12, 0, -1):
        rx = 165 + i * 7
        ry = 58 + i * 3
        shade = 18 - i
        col = f"#{shade:02x}{shade:02x}{shade + 2:02x}"
        t.penup()
        t.color(col, col)
        t.goto(10, -275 - ry)
        t.pendown()
        t.begin_fill()
        for step in range(60):
            theta = 2 * math.pi * step / 60
            t.goto(10 + rx * math.cos(theta), -275 + ry * math.sin(theta))
        t.end_fill()

    # 2. Build all 27 cubies (3x3x3 grid from -1 to +1)
    cubies = []
    step_size = 1.02  # Slight gap between cubies for realistic seam lines
    half_c = 0.485  # Half-width of each individual plastic cubie

    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            for iz in (-1, 0, 1):
                cx, cy, cz = ix * step_size, iy * step_size, iz * step_size
                _, _, depth = project(cx, cy, cz)
                cubies.append((depth, ix, iy, iz, cx, cy, cz))

    # Painter's Algorithm: draw furthest cubies first, closest cubies last
    cubies.sort(key=lambda item: item[0], reverse=True)

    # Face definitions: (name, normal, u_axis, v_axis, condition_fn)
    faces = [
        ("U", (0, 1, 0), (1, 0, 0), (0, 0, 1), lambda ix, iy, iz: iy == 1),
        ("D", (0, -1, 0), (1, 0, 0), (0, 0, -1), lambda ix, iy, iz: iy == -1),
        ("F", (0, 0, -1), (1, 0, 0), (0, 1, 0), lambda ix, iy, iz: iz == -1),
        ("B", (0, 0, 1), (-1, 0, 0), (0, 1, 0), lambda ix, iy, iz: iz == 1),
        ("R", (1, 0, 0), (0, 0, 1), (0, 1, 0), lambda ix, iy, iz: ix == 1),
        ("L", (-1, 0, 0), (0, 0, -1), (0, 1, 0), lambda ix, iy, iz: ix == -1),
    ]

    for _, ix, iy, iz, cx, cy, cz in cubies:
        # Collect visible faces of this individual cubie sorted back-to-front
        cubie_faces = []
        for fname, normal, u_ax, v_ax, is_outer in faces:
            r_norm = rotate_3d(*normal)
            # Back-face culling: skip faces pointing away from camera (-Z is toward viewer)
            face_center = (
                cx + normal[0] * half_c,
                cy + normal[1] * half_c,
                cz + normal[2] * half_c,
            )
            _, _, fz = project(*face_center)
            if r_norm[2] < 0.18:
                cubie_faces.append(
                    (fz, fname, normal, u_ax, v_ax, is_outer(ix, iy, iz))
                )

        cubie_faces.sort(key=lambda f: f[0], reverse=True)

        for _, fname, normal, u_ax, v_ax, has_sticker in cubie_faces:
            # Draw black ABS plastic cubie face with beveled edge highlight
            fc = (
                cx + normal[0] * half_c,
                cy + normal[1] * half_c,
                cz + normal[2] * half_c,
            )
            plastic_pts_3d = make_rounded_sticker_pts(
                fc, u_ax, v_ax, half_c, radius=0.05, steps=3
            )
            plastic_pts_2d = [(px, py) for px, py, _ in (project(*p) for p in plastic_pts_3d)]

            plastic_col = shade_color(PALETTE["CORE"], normal, is_plastic=True)
            edge_col = blend_with_white(plastic_col, 0.16)
            draw_poly(plastic_pts_2d, plastic_col, edge_col, pen_size=1.2)

            # Draw vinyl sticker on exterior faces
            if has_sticker and fname in STICKER_COLORS:
                # Map (ix, iy, iz) to 3x3 sticker grid indices
                if fname == "U":
                    row, col = 1 - iz, ix + 1
                elif fname == "F":
                    row, col = 1 - iy, ix + 1
                elif fname == "R":
                    row, col = 1 - iy, iz + 1

                color_key = STICKER_COLORS[fname][row][col]
                base_rgb = PALETTE[color_key]

                # Slightly offset sticker outward from plastic surface
                sc = (
                    fc[0] + normal[0] * 0.008,
                    fc[1] + normal[1] * 0.008,
                    fc[2] + normal[2] * 0.008,
                )
                sticker_3d = make_rounded_sticker_pts(
                    sc, u_ax, v_ax, half_size=0.415, radius=0.065, steps=4
                )
                sticker_2d = [(px, py) for px, py, _ in (project(*p) for p in sticker_3d)]

                fill_hex = shade_color(base_rgb, normal)
                gloss_border = blend_with_white(fill_hex, 0.32)
                draw_poly(sticker_2d, fill_hex, gloss_border, pen_size=1.3)

                # Subtle diagonal specular sheen on top-lit stickers
                if fname in ("U", "F"):
                    sheen_3d = make_rounded_sticker_pts(
                        (
                            sc[0] - u_ax[0] * 0.08 + v_ax[0] * 0.08,
                            sc[1] - u_ax[1] * 0.08 + v_ax[1] * 0.08,
                            sc[2] - u_ax[2] * 0.08 + v_ax[2] * 0.08,
                        ),
                        u_ax,
                        v_ax,
                        half_size=0.22,
                        radius=0.05,
                        steps=3,
                    )
                    sheen_2d = [(px, py) for px, py, _ in (project(*p) for p in sheen_3d)]
                    sheen_col = blend_with_white(fill_hex, 0.14)
                    draw_poly(sheen_2d, sheen_col)


draw_rubiks_cube()
screen.update()
screen.mainloop()
