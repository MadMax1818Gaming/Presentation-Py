
def draw_apollo_wheel(cx, cy, r_outer, is_front):
    # Deep dark wheel arch cavity
    draw_circle_centered(cx, cy, r_outer + 6, "#040609")
    draw_circle_centered(cx, cy, r_outer, "#10141c", "#263042", 2)
    draw_arc_ring(cx, cy, r_outer - 4, 30, 150, "#334155", 2)
    draw_circle_centered(cx, cy, r_outer - 13, "#090c12", "#475569", 1)

    # Forged motorsport wheel outer lip
    r_rim = r_outer - 16
    draw_circle_centered(cx, cy, r_rim, "#141a26", "#94a3b8", 2)

    r_rotor = r_rim - 7
    draw_circle_centered(cx, cy, r_rotor, "#475569", "#64748b", 1)
    draw_circle_centered(cx, cy, r_rotor - 7, "#334155")

    # Brake disc ventilation details
    for d_ang in range(0, 360, 24):
        rad = math.radians(d_ang)

        draw_line([
            (
                cx + (r_rotor - 6) * math.cos(rad),
                cy + (r_rotor - 6) * math.sin(rad)
            ),
            (
                cx + (r_rotor - 1) * math.cos(rad + 0.08),
                cy + (r_rotor - 1) * math.sin(rad + 0.08)
            )
        ], "#1e293b", 1)

    # Blue brake caliper
    if is_front:
        caliper_pts = [
            (cx + 12, cy + 25),
            (cx + 27, cy + 10),
            (cx + 19, cy + 2),
            (cx + 6, cy + 17)
        ]
    else:
        caliper_pts = [
            (cx - 27, cy + 10),
            (cx - 12, cy + 25),
            (cx - 6, cy + 17),
            (cx - 19, cy + 2)
        ]

    draw_poly(caliper_pts, "#2563eb", "#93c5fd", 1)

    # Five double-spoke groups
    for i in range(5):
        base_deg = i * 72 + 18

        for offset_deg in [-13, 13]:
            ang = math.radians(base_deg + offset_deg)
            ang_in = math.radians(base_deg + offset_deg * 0.55)

            p1 = (
                cx + 10 * math.cos(ang_in - 0.14),
                cy + 10 * math.sin(ang_in - 0.14)
            )

            p2 = (
                cx + (r_rim - 2) * math.cos(ang - 0.06),
                cy + (r_rim - 2) * math.sin(ang - 0.06)
            )

            p3 = (
                cx + (r_rim - 2) * math.cos(ang + 0.06),
                cy + (r_rim - 2) * math.sin(ang + 0.06)
            )

            p4 = (
                cx + 10 * math.cos(ang_in + 0.14),
                cy + 10 * math.sin(ang_in + 0.14)
            )

            draw_poly(
                [p1, p2, p3, p4],
                "#0d121c",
                "#cbd5e1",
                1
            )

    # Central hub
    draw_circle_centered(cx, cy, 10, "#1e293b", "#e2e8f0", 2)
    draw_circle_centered(cx, cy, 5, "#38bdf8", "#e0f2fe", 1)


# Draw both wheels
draw_apollo_wheel(-254, -58, 55, True)
draw_apollo_wheel(250, -58, 58, False)

screen.update()
turtle.done()
