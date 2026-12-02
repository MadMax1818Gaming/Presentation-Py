import math
import turtle

screen = turtle.Screen()
screen.setup(850, 850)
screen.bgcolor("#121316")
screen.title("Realistic 3D Rubik's Cube")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

FOV = 650
CAMERA_DIST = 7.5
ANGLE_X = math.radians(28)
ANGLE_Y = math.radians(-38)
ANGLE_Z = math.radians(8)

RAW_LIGHT = (0.45, 0.75, -0.48)
L_MAG = math.sqrt(sum(c * c for c in RAW_LIGHT))
LIGHT_DIR = (RAW_LIGHT[0] / L_MAG, RAW_LIGHT[1] / L_MAG, RAW_LIGHT[2] / L_MAG)

PALETTE_U = (245, 245, 242)
PALETTE_D = (255, 213, 0)
PALETTE_F = (196, 30, 58)
PALETTE_B = (255, 88, 0)
PALETTE_L = (0, 158, 96)
PALETTE_R = (0, 81, 186)
PALETTE_CORE = (22, 23, 26)

STICKERS_U = [
    ["U", "R", "F"],
    ["L", "U", "U"],
    ["B", "D", "R"],
]
STICKERS_D = [
    ["D", "F", "L"],
    ["R", "D", "B"],
    ["U", "L", "D"],
]
STICKERS_F = [
    ["F", "U", "L"],
    ["R", "F", "B"],
    ["D", "F", "U"],
]
STICKERS_B = [
    ["B", "L", "U"],
    ["D", "B", "F"],
    ["R", "U", "B"],
]
STICKERS_R = [
    ["R", "B", "U"],
    ["F", "R", "D"],
    ["L", "U", "R"],
]
STICKERS_L = [
    ["L", "D", "B"],
    ["U", "L", "F"],
    ["B", "R", "L"],
]


def get_rgb(code):
    if code == "U":
        return PALETTE_U
    elif code == "D":
        return PALETTE_D
    elif code == "F":
        return PALETTE_F
    elif code == "B":
        return PALETTE_B
    elif code == "L":
        return PALETTE_L
    elif code == "R":
        return PALETTE_R
    return PALETTE_CORE


def clamp_byte(val):
    v = int(val)
    if v < 0:
        return 0
    if v > 255:
        return 255
    return v


def to_hex(r, g, b):
    r_i = clamp_byte(r)
    g_i = clamp_byte(g)
    b_i = clamp_byte(b)
    digits = "0123456789abcdef"
    return (
        "#"
        + digits[r_i // 16]
        + digits[r_i % 16]
        + digits[g_i // 16]
        + digits[g_i % 16]
        + digits[b_i // 16]
        + digits[b_i % 16]
    )


def rotate_3d(x, y, z):
    y1 = y * math.cos(ANGLE_X) - z * math.sin(ANGLE_X)
    z1 = y * math.sin(ANGLE_X) + z * math.cos(ANGLE_X)
    x1 = x

    x2 = x1 * math.cos(ANGLE_Y) + z1 * math.sin(ANGLE_Y)
    z2 = -x1 * math.sin(ANGLE_Y) + z1 * math.cos(ANGLE_Y)
    y2 = y1

    x3 = x2 * math.cos(ANGLE_Z) - y2 * math.sin(ANGLE_Z)
    y3 = x2 * math.sin(ANGLE_Z) + y2 * math.cos(ANGLE_Z)
    z3 = z2

    return x3, y3, z3


def project(x, y, z):
    rx, ry, rz = rotate_3d(x, y, z)
    factor = FOV / (CAMERA_DIST + rz)
    return rx * factor, ry * factor, rz


def shade_rgb(rgb, normal, is_plastic=False):
    nx, ny, nz = rotate_3d(normal[0], normal[1], normal[2])
    dot = nx * LIGHT_DIR[0] + ny * LIGHT_DIR[1] + nz * LIGHT_DIR[2]
    intensity = max(0.0, dot)

    ambient = 0.56 if not is_plastic else 0.35
    diffuse = 0.44 if not is_plastic else 0.65
    brightness = ambient + diffuse * intensity
    if brightness > 1.08:
        brightness = 1.08

    return (rgb[0] * brightness, rgb[1] * brightness, rgb[2] * brightness)


def lighten_rgb(rgb, amount=0.32):
    return (
        rgb[0] + (255 - rgb[0]) * amount,
        rgb[1] + (255 - rgb[1]) * amount,
        rgb[2] + (255 - rgb[2]) * amount,
    )


def draw_poly(pts_2d, fill_col, border_col="", pen_size=1):
    t.penup()
    t.goto(pts_2d[0][0], pts_2d[0][1])
    t.pencolor(border_col if border_col != "" else fill_col)
    t.fillcolor(fill_col)
    t.pensize(pen_size)
    t.pendown()
    t.begin_fill()
    for px, py in pts_2d[1:]:
        t.goto(px, py)
    t.goto(pts_2d[0][0], pts_2d[0][1])
    t.end_fill()


def make_rounded_sticker_pts(center_3d, u_axis, v_axis, half_size, radius, steps=3):
    pts = []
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


def sort_by_depth_desc(items):
    arr = list(items)
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if arr[j][0] > arr[max_idx][0]:
                max_idx = j
        temp = arr[i]
        arr[i] = arr[max_idx]
        arr[max_idx] = temp
    return arr


def draw_rubiks_cube():
    cubies = []
    step_size = 1.02
    half_c = 0.485

    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            for iz in (-1, 0, 1):
                cx, cy, cz = ix * step_size, iy * step_size, iz * step_size
                px, py, depth = project(cx, cy, cz)
                cubies.append((depth, ix, iy, iz, cx, cy, cz))

    cubies = sort_by_depth_desc(cubies)

    face_defs = [
        ("U", (0, 1, 0), (1, 0, 0), (0, 0, 1)),
        ("D", (0, -1, 0), (1, 0, 0), (0, 0, -1)),
        ("F", (0, 0, -1), (1, 0, 0), (0, 1, 0)),
        ("B", (0, 0, 1), (-1, 0, 0), (0, 1, 0)),
        ("R", (1, 0, 0), (0, 0, 1), (0, 1, 0)),
        ("L", (-1, 0, 0), (0, 0, -1), (0, 1, 0)),
    ]

    for depth, ix, iy, iz, cx, cy, cz in cubies:
        cubie_faces = []
        for fname, normal, u_ax, v_ax in face_defs:
            r_norm = rotate_3d(normal[0], normal[1], normal[2])
            if r_norm[2] < 0.25:
                fc = (
                    cx + normal[0] * half_c,
                    cy + normal[1] * half_c,
                    cz + normal[2] * half_c,
                )
                fx, fy, fz = project(fc[0], fc[1], fc[2])
                is_outer = False
                if fname == "U" and iy == 1:
                    is_outer = True
                elif fname == "D" and iy == -1:
                    is_outer = True
                elif fname == "F" and iz == -1:
                    is_outer = True
                elif fname == "B" and iz == 1:
                    is_outer = True
                elif fname == "R" and ix == 1:
                    is_outer = True
                elif fname == "L" and ix == -1:
                    is_outer = True
                cubie_faces.append((fz, fname, normal, u_ax, v_ax, is_outer))

        cubie_faces = sort_by_depth_desc(cubie_faces)

        for fz, fname, normal, u_ax, v_ax, has_sticker in cubie_faces:
            fc = (
                cx + normal[0] * half_c,
                cy + normal[1] * half_c,
                cz + normal[2] * half_c,
            )
            plastic_3d = make_rounded_sticker_pts(fc, u_ax, v_ax, half_c, 0.05, 2)
            plastic_2d = []
            for p in plastic_3d:
                px, py, pz = project(p[0], p[1], p[2])
                plastic_2d.append((px, py))

            p_rgb = shade_rgb(PALETTE_CORE, normal, True)
            e_rgb = lighten_rgb(p_rgb, 0.16)
            draw_poly(
                plastic_2d,
                to_hex(p_rgb[0], p_rgb[1], p_rgb[2]),
                to_hex(e_rgb[0], e_rgb[1], e_rgb[2]),
                1.2,
            )

            if has_sticker:
                if fname == "U":
                    row, col = 1 - iz, ix + 1
                    code = STICKERS_U[row][col]
                elif fname == "D":
                    row, col = iz + 1, ix + 1
                    code = STICKERS_D[row][col]
                elif fname == "F":
                    row, col = 1 - iy, ix + 1
                    code = STICKERS_F[row][col]
                elif fname == "B":
                    row, col = 1 - iy, 1 - ix
                    code = STICKERS_B[row][col]
                elif fname == "R":
                    row, col = 1 - iy, iz + 1
                    code = STICKERS_R[row][col]
                else:
                    row, col = 1 - iy, 1 - iz
                    code = STICKERS_L[row][col]

                base_rgb = get_rgb(code)
                sc = (
                    fc[0] + normal[0] * 0.008,
                    fc[1] + normal[1] * 0.008,
                    fc[2] + normal[2] * 0.008,
                )
                sticker_3d = make_rounded_sticker_pts(sc, u_ax, v_ax, 0.415, 0.065, 3)
                sticker_2d = []
                for p in sticker_3d:
                    px, py, pz = project(p[0], p[1], p[2])
                    sticker_2d.append((px, py))

                s_rgb = shade_rgb(base_rgb, normal, False)
                g_rgb = lighten_rgb(s_rgb, 0.32)
                s_hex = to_hex(s_rgb[0], s_rgb[1], s_rgb[2])
                g_hex = to_hex(g_rgb[0], g_rgb[1], g_rgb[2])
                draw_poly(sticker_2d, s_hex, g_hex, 1.3)

                if fname == "U" or fname == "F" or fname == "R":
                    sheen_c = (
                        sc[0] - u_ax[0] * 0.08 + v_ax[0] * 0.08,
                        sc[1] - u_ax[1] * 0.08 + v_ax[1] * 0.08,
                        sc[2] - u_ax[2] * 0.08 + v_ax[2] * 0.08,
                    )
                    sheen_3d = make_rounded_sticker_pts(
                        sheen_c, u_ax, v_ax, 0.22, 0.05, 2
                    )
                    sheen_2d = []
                    for p in sheen_3d:
                        px, py, pz = project(p[0], p[1], p[2])
                        sheen_2d.append((px, py))
                    sh_rgb = lighten_rgb(s_rgb, 0.14)
                    draw_poly(
                        sheen_2d, to_hex(sh_rgb[0], sh_rgb[1], sh_rgb[2]), "", 1
                    )


draw_rubiks_cube()
screen.update()
turtle.done()
