"""Original procedural artwork for 5 December 2026.

Fifteen full scenes (heroes + grid cards), pictograms for
the ALSO lines and a simplified world map. Each drawing is
composed for its own story from rectangles, ellipses,
polygons and gradients on the shared canvas. No photos,
no stock art, no generated imagery: clean vector-editorial
shapes with layered depth, in the navy / ivory / gold
premium palette.
"""
import math

SS = 2


def D(v):
    return int(round(v * SS))


def wash(cv, x, y, w, h, top, bottom):
    cv.vgrad(D(x), D(y), D(w), D(h), top, bottom)


def halo(cv, cx, cy, r, rgb):
    for step in range(4, 0, -1):
        cv.circle(D(cx), D(cy), D(r * step / 4), rgb,
                  alpha=20 + 16 * (4 - step))


def sun_disc(cv, cx, cy, r, rgb=(246, 196, 92)):
    halo(cv, cx, cy, r * 2.1, rgb)
    cv.circle(D(cx), D(cy), D(r), rgb)


def person(cv, cx, cy, height, rgb):
    cv.circle(D(cx), D(cy - height * 0.4), D(height * 0.11), rgb)
    cv.poly([(D(cx - height * 0.13), D(cy - height * 0.28)),
             (D(cx + height * 0.13), D(cy - height * 0.28)),
             (D(cx + height * 0.09), D(cy + height * 0.12)),
             (D(cx - height * 0.09), D(cy + height * 0.12))], rgb)
    cv.line(D(cx - height * 0.05), D(cy + height * 0.12),
            D(cx - height * 0.1), D(cy + height * 0.48), rgb,
            thick=max(1, D(height * 0.07)))
    cv.line(D(cx + height * 0.05), D(cy + height * 0.12),
            D(cx + height * 0.1), D(cy + height * 0.48), rgb,
            thick=max(1, D(height * 0.07)))


def crowd(cv, x, y, w, h, rgb, n=7):
    for i in range(n):
        cx = x + w * (i + 0.5) / n
        person(cv, cx, y + h * 0.55, h * (0.75 + 0.12 * (i % 3) / 2), rgb)


def tower(cv, x, y, w, h, rgb, lit=(255, 208, 115)):
    cv.rect(D(x), D(y), D(w), D(h), rgb)
    cols = max(2, int(w // 7))
    rows = max(2, int(h // 8))
    for row in range(rows):
        for col in range(cols):
            if (row * 5 + col * 3) % 10 < 6:
                cv.rect(D(x + 3 + col * (w - 6) / cols),
                        D(y + 3 + row * (h - 6) / rows), D(3), D(4), lit)


def portico(cv, x, y, w, h, rgb):
    cv.poly([(D(x), D(y + h * 0.3)), (D(x + w / 2), D(y)),
             (D(x + w), D(y + h * 0.3))], rgb)
    cv.rect(D(x), D(y + h * 0.3), D(w), D(h * 0.07), rgb)
    for i in range(6):
        cx = x + w * (0.08 + 0.84 * i / 5)
        cv.rect(D(cx - w * 0.025), D(y + h * 0.38), D(w * 0.05),
                D(h * 0.42), rgb)
    cv.rect(D(x), D(y + h * 0.8), D(w), D(h * 0.06), rgb)
    cv.rect(D(x - w * 0.04), D(y + h * 0.86), D(w * 1.08), D(h * 0.05), rgb)
    cv.rect(D(x - w * 0.08), D(y + h * 0.91), D(w * 1.16), D(h * 0.05), rgb)


def ridge(cv, x, y, w, h, rgb, seed=3):
    pts = [(D(x), D(y + h))]
    steps = 7
    for i in range(steps + 1):
        px = x + w * i / steps
        py = y + h * (0.25 + 0.55 * abs(math.sin(seed + i * 1.7)))
        pts.append((D(px), D(py)))
    pts.append((D(x + w), D(y + h)))
    cv.poly(pts, rgb)


def waves(cv, x, y, w, h, rgb, rows=3):
    for r in range(rows):
        wy = y + h * (r + 0.5) / rows
        pts = []
        for i in range(17):
            px = x + w * i / 16
            py = wy + math.sin(i * 1.1 + r) * h * 0.06
            pts.append((D(px), D(py)))
        for a, b in zip(pts, pts[1:]):
            cv.line(a[0], a[1], b[0], b[1], rgb, thick=D(1.4))


def flag_pole(cv, cx, top, h, rgb, cloth):
    cv.line(D(cx), D(top), D(cx), D(top + h), rgb, thick=D(1.6))
    cv.poly([(D(cx), D(top)), (D(cx + h * 0.34), D(top + h * 0.08)),
             (D(cx), D(top + h * 0.16))], cloth)


# ------------------------- hero + grid scenes -------------------------

def scene_vote(cv, x, y, w, h):
    # Reconstructed polling station: ballot table with sign, marble
    # drums, officials behind the table, voter queue in front.
    wash(cv, x, y, w, h, (250, 236, 196), (238, 196, 130))
    sun_disc(cv, x + w * 0.9, y + h * 0.2, h * 0.12)
    cv.rect(D(x), D(y + h * 0.8), D(w), D(h * 0.2), (150, 104, 62))
    # sign board above the table
    cv.rect(D(x + w * 0.3), D(y + h * 0.08), D(w * 0.4), D(h * 0.16),
            (252, 250, 244))
    cv.frame(D(x + w * 0.3), D(y + h * 0.08), D(w * 0.4), D(h * 0.16),
             (52, 64, 92), thick=D(1.6))
    cv.rect(D(x + w * 0.36), D(y + h * 0.13), D(w * 0.28), D(h * 0.05),
            (52, 64, 92))
    # officials behind the table
    for i in range(3):
        person(cv, x + w * (0.38 + 0.12 * i), y + h * 0.42, h * 0.3,
               (52, 64, 92))
    # ballot table
    cv.rect(D(x + w * 0.26), D(y + h * 0.52), D(w * 0.48), D(h * 0.05),
            (110, 76, 44))
    cv.rect(D(x + w * 0.29), D(y + h * 0.57), D(w * 0.05), D(h * 0.23),
            (110, 76, 44))
    cv.rect(D(x + w * 0.66), D(y + h * 0.57), D(w * 0.05), D(h * 0.23),
            (110, 76, 44))
    # marble drums on and beside the table
    for i, dx in enumerate((0.32, 0.44, 0.56, 0.8)):
        dy = y + h * (0.3 if i < 3 else 0.46)
        cv.rect(D(x + w * dx), D(dy), D(w * 0.09), D(h * 0.22), (52, 64, 92))
        cv.rect(D(x + w * dx), D(dy), D(w * 0.09), D(h * 0.045),
                (214, 180, 92))
        cv.circle(D(x + w * (dx + 0.045)), D(dy + h * 0.12), D(h * 0.035),
                  (252, 250, 244))
    cv.circle(D(x + w * 0.485), D(y + h * 0.26), D(h * 0.045), (184, 58, 50))
    # voter queue, left foreground
    crowd(cv, x + w * 0.04, y + h * 0.5, w * 0.2, h * 0.3, (62, 48, 40), n=4)
    person(cv, x + w * 0.9, y + h * 0.62, h * 0.34, (120, 60, 48))


def scene_dam(cv, x, y, w, h):
    wash(cv, x, y, w, h, (22, 32, 62), (92, 76, 90))
    cv.circle(D(x + w * 0.84), D(y + h * 0.2), D(h * 0.09), (238, 232, 205))
    # incoming streaks
    for i, (sx, sy) in enumerate(((0.08, 0.12), (0.3, 0.06), (0.55, 0.16))):
        cv.line(D(x + w * sx), D(y + h * sy), D(x + w * (sx + 0.2)),
                D(y + h * (sy + 0.3)), (246, 196, 92), thick=D(1.6))
        cv.circle(D(x + w * (sx + 0.2)), D(y + h * (sy + 0.3)), D(h * 0.03),
                  (255, 220, 150))
    # dam wall and water
    cv.poly([(D(x + w * 0.06), D(y + h * 0.52)), (D(x + w * 0.94), D(y + h * 0.52)),
             (D(x + w * 0.88), D(y + h * 0.86)), (D(x + w * 0.12), D(y + h * 0.86))],
            (128, 138, 158))
    cv.rect(D(x + w * 0.06), D(y + h * 0.5), D(w * 0.88), D(h * 0.035),
            (214, 180, 92))
    for i in range(5):
        cv.rect(D(x + w * (0.16 + 0.15 * i)), D(y + h * 0.58), D(w * 0.08),
                D(h * 0.2), (52, 104, 186))
        cv.line(D(x + w * (0.2 + 0.15 * i)), D(y + h * 0.8),
                D(x + w * (0.2 + 0.15 * i)), D(y + h * 0.88),
                (220, 242, 255), thick=D(1.6))
    cv.rect(D(x), D(y + h * 0.86), D(w), D(h * 0.14), (40, 84, 150))
    waves(cv, x + w * 0.1, y + h * 0.88, w * 0.8, h * 0.09, (150, 196, 240), rows=1)
    halo(cv, x + w * 0.62, y + h * 0.5, h * 0.16, (255, 150, 45))


def scene_court(cv, x, y, w, h):
    # Reconstructed institutional building: columned portico, steps,
    # and a US flag flying at the right of the facade.
    wash(cv, x, y, w, h, (236, 228, 208), (206, 192, 162))
    portico(cv, x + w * 0.1, y + h * 0.14, w * 0.62, h * 0.6, (92, 98, 116))
    # steps
    for i in range(3):
        cv.rect(D(x + w * (0.12 - 0.02 * i)), D(y + h * (0.74 + 0.045 * i)),
                D(w * (0.58 + 0.04 * i)), D(h * 0.04), (168, 156, 130))
    # US flag on a tall pole
    fx = x + w * 0.8
    cv.line(D(fx), D(y + h * 0.06), D(fx), D(y + h * 0.82), (70, 76, 96),
            thick=D(1.8))
    fw, fh = w * 0.17, h * 0.2
    for i in range(5):
        cv.rect(D(fx), D(y + h * 0.06 + fh * i / 5), D(fw), D(fh / 5),
                (184, 58, 50) if i % 2 == 0 else (252, 250, 244))
    cv.rect(D(fx), D(y + h * 0.06), D(fw * 0.45), D(fh * 0.55), (36, 52, 110))
    for r in range(3):
        for c in range(3):
            cv.circle(D(fx + fw * (0.08 + 0.13 * c)),
                      D(y + h * 0.06 + fh * (0.12 + 0.18 * r)),
                      D(h * 0.012), (252, 250, 244))
    cv.rect(D(x), D(y + h * 0.86), D(w), D(h * 0.14), (150, 138, 112))
    # distant squad silhouettes on the steps
    for i in range(4):
        cx = x + w * (0.24 + 0.11 * i)
        person(cv, cx, y + h * 0.78, h * 0.16, (44, 48, 64))


def scene_mine(cv, x, y, w, h):
    # Reconstructed desert mine: layered ridges, terraced pit,
    # headframe, conveyor and a haul truck in the foreground.
    wash(cv, x, y, w, h, (252, 222, 168), (226, 168, 104))
    sun_disc(cv, x + w * 0.12, y + h * 0.16, h * 0.1)
    ridge(cv, x, y + h * 0.26, w, h * 0.44, (168, 116, 72), seed=5)
    ridge(cv, x, y + h * 0.42, w, h * 0.32, (146, 96, 58), seed=9)
    # terraced open pit, left
    for i in range(3):
        cv.poly([(D(x + w * (0.04 + 0.05 * i)), D(y + h * (0.62 + 0.07 * i))),
                 (D(x + w * (0.42 - 0.04 * i)), D(y + h * (0.62 + 0.07 * i))),
                 (D(x + w * (0.38 - 0.04 * i)), D(y + h * (0.69 + 0.07 * i))),
                 (D(x + w * (0.08 + 0.05 * i)), D(y + h * (0.69 + 0.07 * i)))],
                (128 - 14 * i, 84 - 10 * i, 50 - 6 * i))
    # headframe with cross bracing
    hx = x + w * 0.6
    cv.line(D(hx), D(y + h * 0.84), D(hx + w * 0.09), D(y + h * 0.26),
            (52, 48, 48), thick=D(2.4))
    cv.line(D(hx + w * 0.18), D(y + h * 0.84), D(hx + w * 0.09),
            D(y + h * 0.26), (52, 48, 48), thick=D(2.4))
    cv.line(D(hx + w * 0.03), D(y + h * 0.62), D(hx + w * 0.15),
            D(y + h * 0.62), (52, 48, 48), thick=D(1.6))
    cv.circle(D(hx + w * 0.09), D(y + h * 0.26), D(h * 0.05), (52, 48, 48))
    cv.line(D(hx + w * 0.09), D(y + h * 0.26), D(hx + w * 0.09),
            D(y + h * 0.5), (52, 48, 48), thick=D(1.2))
    # conveyor to the processing shed
    cv.line(D(hx + w * 0.12), D(y + h * 0.44), D(x + w * 0.94),
            D(y + h * 0.66), (84, 78, 72), thick=D(2))
    cv.rect(D(x + w * 0.86), D(y + h * 0.62), D(w * 0.12), D(h * 0.2),
            (84, 78, 72))
    cv.poly([(D(x + w * 0.85), D(y + h * 0.62)), (D(x + w * 0.92),
             D(y + h * 0.54)), (D(x + w * 0.99), D(y + h * 0.62))],
            (62, 58, 54))
    cv.rect(D(x), D(y + h * 0.84), D(w), D(h * 0.16), (96, 64, 38))
    # haul truck silhouette
    tx, ty = x + w * 0.44, y + h * 0.76
    cv.rect(D(tx), D(ty), D(w * 0.13), D(h * 0.07), (58, 52, 48))
    cv.rect(D(tx + w * 0.13), D(ty + h * 0.02), D(w * 0.05), D(h * 0.05),
            (58, 52, 48))
    cv.circle(D(tx + w * 0.03), D(ty + h * 0.085), D(h * 0.028), (40, 36, 34))
    cv.circle(D(tx + w * 0.1), D(ty + h * 0.085), D(h * 0.028), (40, 36, 34))
    halo(cv, x + w * 0.24, y + h * 0.52, h * 0.11, (255, 150, 45))


def scene_forum(cv, x, y, w, h):
    wash(cv, x, y, w, h, (24, 40, 78), (58, 84, 130))
    # Doha skyline
    heights = (0.42, 0.62, 0.5, 0.72, 0.44, 0.58, 0.38)
    for i, hh in enumerate(heights):
        tower(cv, x + w * (0.06 + 0.13 * i), y + h * (0.86 - hh),
              w * 0.09, h * hh, (34, 52, 88))
    cv.poly([(D(x + w * 0.44), D(y + h * 0.86)), (D(x + w * 0.5), D(y + h * 0.12)),
             (D(x + w * 0.56), D(y + h * 0.86))], (214, 180, 92))
    cv.rect(D(x), D(y + h * 0.86), D(w), D(h * 0.14), (30, 62, 108))
    waves(cv, x + w * 0.08, y + h * 0.89, w * 0.84, h * 0.08, (140, 184, 232), rows=1)


def scene_port(cv, x, y, w, h):
    # Reconstructed port: pier with two cranes, container stacks,
    # a berthed ship, and the strike streak over the water.
    wash(cv, x, y, w, h, (36, 54, 96), (110, 96, 110))
    cv.rect(D(x), D(y + h * 0.68), D(w), D(h * 0.32), (34, 74, 128))
    # berthed ship, left
    cv.poly([(D(x + w * 0.04), D(y + h * 0.62)), (D(x + w * 0.34),
             D(y + h * 0.62)), (D(x + w * 0.3), D(y + h * 0.74)),
             (D(x + w * 0.08), D(y + h * 0.74))], (44, 48, 64))
    cv.rect(D(x + w * 0.24), D(y + h * 0.5), D(w * 0.07), D(h * 0.12),
            (220, 216, 204))
    for i, cc in enumerate(((184, 58, 50), (52, 104, 186), (214, 180, 92))):
        cv.rect(D(x + w * (0.07 + 0.06 * i)), D(y + h * 0.54), D(w * 0.05),
                D(h * 0.08), cc)
    # pier deck and piles
    cv.rect(D(x + w * 0.36), D(y + h * 0.6), D(w * 0.6), D(h * 0.06),
            (96, 100, 112))
    for i in range(4):
        cv.rect(D(x + w * (0.42 + 0.14 * i)), D(y + h * 0.66), D(w * 0.02),
                D(h * 0.14), (72, 76, 88))
    # container stacks on the pier
    for i, cc in enumerate(((184, 58, 50), (52, 104, 186), (74, 140, 90),
                            (214, 180, 92))):
        cv.rect(D(x + w * (0.78 + 0.05 * (i % 2))),
                D(y + h * (0.52 - 0.09 * (i // 2))), D(w * 0.045),
                D(h * 0.08), cc)
    # two cranes
    for cx in (0.46, 0.66):
        cv.line(D(x + w * cx), D(y + h * 0.6), D(x + w * cx),
                D(y + h * 0.2), (214, 180, 92), thick=D(2.4))
        cv.line(D(x + w * cx), D(y + h * 0.2), D(x + w * (cx + 0.16)),
                D(y + h * 0.2), (214, 180, 92), thick=D(2.4))
        cv.line(D(x + w * (cx + 0.13)), D(y + h * 0.2),
                D(x + w * (cx + 0.13)), D(y + h * 0.36), (214, 180, 92),
                thick=D(1.3))
    cv.rect(D(x + w * 0.56), D(y + h * 0.36), D(w * 0.07), D(h * 0.07),
            (184, 58, 50))
    # missile streak and splash at the pier
    cv.line(D(x + w * 0.9), D(y + h * 0.05), D(x + w * 0.72), D(y + h * 0.58),
            (246, 196, 92), thick=D(1.8))
    halo(cv, x + w * 0.72, y + h * 0.6, h * 0.14, (255, 150, 45))
    waves(cv, x + w * 0.06, y + h * 0.78, w * 0.88, h * 0.15, (150, 196, 240))


def scene_protest(cv, x, y, w, h):
    wash(cv, x, y, w, h, (240, 228, 204), (214, 192, 160))
    tower(cv, x + w * 0.06, y + h * 0.14, w * 0.16, h * 0.56, (150, 138, 118))
    tower(cv, x + w * 0.78, y + h * 0.1, w * 0.16, h * 0.6, (140, 128, 110))
    cv.rect(D(x), D(y + h * 0.72), D(w), D(h * 0.28), (120, 108, 92))
    crowd(cv, x + w * 0.14, y + h * 0.52, w * 0.72, h * 0.3, (58, 52, 58), n=9)
    for i, cx in enumerate((0.3, 0.52, 0.7)):
        cv.rect(D(x + w * cx), D(y + h * 0.3), D(w * 0.1), D(h * 0.1),
                (252, 250, 244) if i % 2 == 0 else (184, 58, 50))


def scene_village(cv, x, y, w, h):
    wash(cv, x, y, w, h, (250, 224, 176), (232, 182, 122))
    ridge(cv, x, y + h * 0.42, w, h * 0.4, (150, 118, 72), seed=4)
    for i in range(4):
        hx = x + w * (0.1 + 0.22 * i)
        cv.rect(D(hx), D(y + h * 0.66), D(w * 0.15), D(h * 0.16), (128, 92, 58))
        cv.poly([(D(hx - w * 0.01), D(y + h * 0.66)), (D(hx + w * 0.075), D(y + h * 0.54)),
                 (D(hx + w * 0.16), D(y + h * 0.66))], (92, 62, 38))
    cv.rect(D(x), D(y + h * 0.82), D(w), D(h * 0.18), (116, 86, 48))
    halo(cv, x + w * 0.34, y + h * 0.6, h * 0.14, (255, 140, 40))


def scene_ship(cv, x, y, w, h):
    wash(cv, x, y, w, h, (150, 200, 236), (90, 150, 210))
    cv.rect(D(x), D(y + h * 0.62), D(w), D(h * 0.38), (36, 92, 156))
    # coast guard cutter
    cv.poly([(D(x + w * 0.14), D(y + h * 0.62)), (D(x + w * 0.62), D(y + h * 0.62)),
             (D(x + w * 0.56), D(y + h * 0.74)), (D(x + w * 0.2), D(y + h * 0.74))],
            (240, 242, 246))
    cv.rect(D(x + w * 0.3), D(y + h * 0.48), D(w * 0.18), D(h * 0.14), (240, 242, 246))
    cv.line(D(x + w * 0.39), D(y + h * 0.48), D(x + w * 0.39), D(y + h * 0.36),
            (60, 70, 90), thick=D(1.8))
    # water cannon arc
    pts = []
    for i in range(13):
        t = i / 12
        px = x + w * (0.44 + 0.34 * t)
        py = y + h * (0.5 - 0.22 * math.sin(t * math.pi) + 0.12 * t)
        pts.append((D(px), D(py)))
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], (220, 242, 255), thick=D(2.2))
    # second vessel far right
    cv.poly([(D(x + w * 0.78), D(y + h * 0.6)), (D(x + w * 0.96), D(y + h * 0.6)),
             (D(x + w * 0.92), D(y + h * 0.7)), (D(x + w * 0.82), D(y + h * 0.7))],
            (70, 90, 120))
    waves(cv, x + w * 0.06, y + h * 0.8, w * 0.88, h * 0.14, (170, 214, 250))


def scene_heat(cv, x, y, w, h):
    wash(cv, x, y, w, h, (252, 214, 150), (244, 160, 92))
    sun_disc(cv, x + w * 0.5, y + h * 0.34, h * 0.17)
    ridge(cv, x, y + h * 0.58, w, h * 0.26, (176, 104, 58), seed=6)
    cv.rect(D(x), D(y + h * 0.8), D(w), D(h * 0.2), (148, 82, 42))
    for i in range(4):
        tx = x + w * (0.14 + 0.22 * i)
        cv.line(D(tx), D(y + h * 0.82), D(tx), D(y + h * 0.64), (80, 52, 30),
                thick=D(2))
        cv.circle(D(tx), D(y + h * 0.6), D(h * 0.07), (70, 110, 52))
    for i in range(3):
        hx = x + w * (0.3 + 0.18 * i)
        cv.line(D(hx), D(y + h * 0.62), D(hx + w * 0.03), D(y + h * 0.5),
                (255, 120, 50), thick=D(1.6))


def scene_smog(cv, x, y, w, h):
    wash(cv, x, y, w, h, (206, 196, 176), (168, 156, 138))
    sun_disc(cv, x + w * 0.78, y + h * 0.26, h * 0.11, (232, 180, 110))
    heights = (0.44, 0.6, 0.38, 0.54, 0.46, 0.64, 0.4)
    for i, hh in enumerate(heights):
        tower(cv, x + w * (0.05 + 0.13 * i), y + h * (0.88 - hh),
              w * 0.1, h * hh, (112, 104, 96), lit=(214, 196, 160))
    for r in range(3):
        cv.rect(D(x), D(y + h * (0.34 + 0.16 * r)), D(w), D(h * 0.09),
                (196, 186, 166), alpha=120)
    cv.rect(D(x), D(y + h * 0.88), D(w), D(h * 0.12), (96, 88, 78))


def scene_bank(cv, x, y, w, h):
    wash(cv, x, y, w, h, (232, 238, 246), (196, 210, 228))
    portico(cv, x + w * 0.2, y + h * 0.18, w * 0.6, h * 0.6, (52, 104, 186))
    cv.circle(D(x + w * 0.5), D(y + h * 0.34), D(h * 0.07), (214, 180, 92))
    cv.rect(D(x), D(y + h * 0.82), D(w), D(h * 0.18), (150, 168, 196))
    for i in range(3):
        person(cv, x + w * (0.36 + 0.14 * i), y + h * 0.72, h * 0.2, (40, 60, 100))


def scene_rocket(cv, x, y, w, h):
    wash(cv, x, y, w, h, (14, 22, 48), (44, 62, 110))
    for i in range(14):
        sx = x + w * ((i * 37) % 100) / 100
        sy = y + h * ((i * 23) % 60) / 100
        cv.circle(D(sx), D(sy), D(1.1), (240, 244, 255))
    rx = x + w * 0.52
    cv.poly([(D(rx - w * 0.045), D(y + h * 0.62)), (D(rx - w * 0.045), D(y + h * 0.3)),
             (D(rx), D(y + h * 0.16)), (D(rx + w * 0.045), D(y + h * 0.3)),
             (D(rx + w * 0.045), D(y + h * 0.62))], (240, 242, 246))
    cv.poly([(D(rx - w * 0.045), D(y + h * 0.62)), (D(rx - w * 0.1), D(y + h * 0.72)),
             (D(rx - w * 0.045), D(y + h * 0.72))], (184, 58, 50))
    cv.poly([(D(rx + w * 0.045), D(y + h * 0.62)), (D(rx + w * 0.1), D(y + h * 0.72)),
             (D(rx + w * 0.045), D(y + h * 0.72))], (184, 58, 50))
    cv.poly([(D(rx - w * 0.03), D(y + h * 0.72)), (D(rx), D(y + h * 0.92)),
             (D(rx + w * 0.03), D(y + h * 0.72))], (255, 170, 60))
    halo(cv, rx, y + h * 0.78, h * 0.14, (255, 160, 60))
    cv.rect(D(x), D(y + h * 0.92), D(w), D(h * 0.08), (24, 36, 66))


def scene_chip(cv, x, y, w, h):
    wash(cv, x, y, w, h, (20, 30, 58), (40, 62, 104))
    cx, cy = x + w * 0.5, y + h * 0.5
    cv.rect(D(cx - w * 0.14), D(cy - h * 0.2), D(w * 0.28), D(h * 0.4), (52, 104, 186))
    cv.rect(D(cx - w * 0.09), D(cy - h * 0.12), D(w * 0.18), D(h * 0.24), (140, 184, 232))
    for i in range(4):
        px = cx - w * 0.1 + w * 0.065 * i
        cv.line(D(px), D(cy - h * 0.2), D(px), D(cy - h * 0.32), (214, 180, 92),
                thick=D(1.6))
        cv.line(D(px), D(cy + h * 0.2), D(px), D(cy + h * 0.32), (214, 180, 92),
                thick=D(1.6))
    halo(cv, cx, cy, h * 0.34, (246, 196, 92))
    cv.circle(D(cx), D(cy), D(h * 0.05), (252, 250, 244))


def scene_boat(cv, x, y, w, h):
    wash(cv, x, y, w, h, (96, 118, 148), (58, 84, 120))
    cv.rect(D(x), D(y + h * 0.64), D(w), D(h * 0.36), (36, 74, 122))
    cv.poly([(D(x + w * 0.2), D(y + h * 0.64)), (D(x + w * 0.72), D(y + h * 0.64)),
             (D(x + w * 0.64), D(y + h * 0.78)), (D(x + w * 0.28), D(y + h * 0.78))],
            (214, 180, 92))
    crowd(cv, x + w * 0.28, y + h * 0.5, w * 0.36, h * 0.18, (30, 34, 48), n=5)
    # white cliffs behind
    cv.poly([(D(x + w * 0.78), D(y + h * 0.64)), (D(x + w * 0.86), D(y + h * 0.3)),
             (D(x + w), D(y + h * 0.38)), (D(x + w), D(y + h * 0.64))],
            (240, 242, 238))
    waves(cv, x + w * 0.05, y + h * 0.84, w * 0.9, h * 0.12, (170, 214, 250))


SCENES = {
    "vote": scene_vote, "dam": scene_dam, "court": scene_court,
    "mine": scene_mine, "forum": scene_forum, "port": scene_port,
    "protest": scene_protest, "village": scene_village,
    "ship": scene_ship, "heat": scene_heat, "smog": scene_smog,
    "bank": scene_bank, "rocket": scene_rocket, "chip": scene_chip,
    "boat": scene_boat,
}


# ------------------------- pictograms -------------------------

def picto(cv, key, cx, cy, s, rgb):
    """Small centred icon, s = half-size in design units."""
    if key == "vote":
        cv.rect(D(cx - s), D(cy - s * 0.6), D(s * 2), D(s * 1.4), rgb)
        cv.circle(D(cx), D(cy - s * 0.85), D(s * 0.35), rgb)
    elif key == "plane":
        cv.poly([(D(cx - s), D(cy + s * 0.2)), (D(cx + s), D(cy - s * 0.5)),
                 (D(cx + s * 0.3), D(cy + s * 0.6)), (D(cx - s * 0.2), D(cy + s * 0.4))], rgb)
    elif key == "flag":
        cv.line(D(cx - s * 0.5), D(cy - s), D(cx - s * 0.5), D(cy + s), rgb,
                thick=D(1.6))
        cv.poly([(D(cx - s * 0.5), D(cy - s)), (D(cx + s), D(cy - s * 0.55)),
                 (D(cx - s * 0.5), D(cy - s * 0.1))], rgb)
    elif key == "ball":
        cv.circle(D(cx), D(cy), D(s), rgb)
        cv.circle(D(cx), D(cy), D(s * 0.35), (252, 250, 244))
    elif key == "ski":
        cv.line(D(cx - s), D(cy + s * 0.6), D(cx + s), D(cy + s * 0.6), rgb,
                thick=D(1.8))
        cv.line(D(cx - s * 0.2), D(cy - s), D(cx + s * 0.5), D(cy + s * 0.55), rgb,
                thick=D(1.8))
    elif key == "ship":
        cv.poly([(D(cx - s), D(cy)), (D(cx + s), D(cy)),
                 (D(cx + s * 0.6), D(cy + s * 0.7)), (D(cx - s * 0.6), D(cy + s * 0.7))], rgb)
        cv.line(D(cx), D(cy), D(cx), D(cy - s), rgb, thick=D(1.6))
    elif key == "forum":
        cv.poly([(D(cx - s), D(cy - s * 0.3)), (D(cx), D(cy - s)),
                 (D(cx + s), D(cy - s * 0.3))], rgb)
        cv.rect(D(cx - s), D(cy - s * 0.2), D(s * 2), D(s * 0.25), rgb)
        cv.rect(D(cx - s * 0.7), D(cy + s * 0.2), D(s * 1.4), D(s * 0.7), rgb)
    elif key == "court":
        cv.line(D(cx), D(cy - s), D(cx), D(cy + s * 0.7), rgb, thick=D(1.8))
        cv.line(D(cx - s), D(cy - s * 0.6), D(cx + s), D(cy - s * 0.6), rgb,
                thick=D(1.8))
        cv.circle(D(cx - s), D(cy - s * 0.2), D(s * 0.32), rgb)
        cv.circle(D(cx + s), D(cy - s * 0.2), D(s * 0.32), rgb)
    elif key == "target":
        cv.circle(D(cx), D(cy), D(s), rgb)
        cv.circle(D(cx), D(cy), D(s * 0.62), (252, 250, 244))
        cv.circle(D(cx), D(cy), D(s * 0.3), rgb)
    elif key == "mic":
        cv.ellipse(D(cx), D(cy - s * 0.4), D(s * 0.45), D(s * 0.65), rgb)
        cv.line(D(cx), D(cy + s * 0.3), D(cx), D(cy + s), rgb, thick=D(1.8))
    elif key == "storm":
        cv.poly([(D(cx + s * 0.2), D(cy - s)), (D(cx - s * 0.5), D(cy + s * 0.25)),
                 (D(cx), D(cy + s * 0.25)), (D(cx - s * 0.2), D(cy + s)),
                 (D(cx + s * 0.6), D(cy - s * 0.1)), (D(cx + s * 0.1), D(cy - s * 0.1))], rgb)
    elif key == "shield":
        cv.poly([(D(cx - s * 0.8), D(cy - s * 0.7)), (D(cx + s * 0.8), D(cy - s * 0.7)),
                 (D(cx + s * 0.8), D(cy + s * 0.1)), (D(cx), D(cy + s)),
                 (D(cx - s * 0.8), D(cy + s * 0.1))], rgb)
    elif key == "chip":
        cv.rect(D(cx - s * 0.7), D(cy - s * 0.7), D(s * 1.4), D(s * 1.4), rgb)
        cv.circle(D(cx), D(cy), D(s * 0.3), (252, 250, 244))
    elif key == "paw":
        cv.ellipse(D(cx), D(cy + s * 0.35), D(s * 0.7), D(s * 0.55), rgb)
        for dx, dy in ((-0.65, -0.35), (-0.22, -0.6), (0.22, -0.6),
                       (0.65, -0.35)):
            cv.circle(D(cx + dx * s), D(cy + dy * s), D(s * 0.28), rgb)
    elif key == "protest":
        person(cv, cx, cy, s * 2, rgb)
    elif key == "bus":
        cv.rect(D(cx - s), D(cy - s * 0.7), D(s * 2), D(s * 1.2), rgb)
        cv.circle(D(cx - s * 0.55), D(cy + s * 0.6), D(s * 0.28), rgb)
        cv.circle(D(cx + s * 0.55), D(cy + s * 0.6), D(s * 0.28), rgb)
    elif key == "trade":
        cv.line(D(cx - s), D(cy + s * 0.5), D(cx - s * 0.3), D(cy - s * 0.2), rgb,
                thick=D(1.8))
        cv.line(D(cx - s * 0.3), D(cy - s * 0.2), D(cx + s * 0.3), D(cy + s * 0.2), rgb,
                thick=D(1.8))
        cv.line(D(cx + s * 0.3), D(cy + s * 0.2), D(cx + s), D(cy - s * 0.6), rgb,
                thick=D(1.8))
    else:
        cv.circle(D(cx), D(cy), D(s * 0.7), rgb)


# ------------------------- world map -------------------------

# Simplified continent outlines as (lon, lat) polygons.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42),
     (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21),
     (-86, 16), (-83, 9), (-79, 9), (-83, 15), (-88, 14), (-92, 15),
     (-97, 16), (-102, 18), (-105, 20), (-110, 23), (-114, 29), (-117, 33),
     (-122, 37), (-124, 46), (-130, 54), (-145, 60), (-158, 58), (-165, 60)],
    [(-79, 9), (-75, 11), (-72, 12), (-64, 10), (-60, 8), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33),
     (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -54),
     (-73, -50), (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-70, -18),
     (-75, -15), (-77, -12), (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-17, 15), (-16, 23), (-13, 28), (-9, 31), (-6, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (35, 24), (37, 22),
     (39, 21), (41, 15), (43, 12), (48, 11), (51, 12), (51, 10), (48, 5),
     (41, -2), (40, -10), (40, -18), (36, -22), (33, -26), (31, -29),
     (27, -33), (20, -35), (17, -32), (14, -28), (12, -18), (13, -12),
     (9, -1), (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (2, 51), (5, 53),
     (8, 54), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 59),
     (30, 60), (28, 66), (32, 70), (45, 68), (60, 69), (75, 72), (90, 75),
     (105, 77), (120, 73), (135, 72), (150, 70), (165, 69), (178, 66),
     (170, 66), (162, 60), (158, 52), (150, 45), (142, 42), (140, 38),
     (135, 35), (129, 33), (122, 31), (120, 26), (114, 22), (108, 16),
     (109, 12), (106, 9), (103, 7), (100, 8), (98, 13), (94, 17), (92, 21),
     (88, 22), (86, 20), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25),
     (57, 26), (52, 25), (50, 29), (48, 28), (43, 12), (42, 15), (39, 21),
     (35, 29), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38),
     (12, 44), (7, 44), (3, 43), (0, 39), (-2, 37), (-6, 36), (-9, 37),
     (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -30),
     (153, -27), (151, -24), (146, -19), (142, -11), (142, -14), (141, -17),
     (136, -15), (135, -12), (132, -11), (126, -14), (122, -17), (117, -20)],
    [(-45, 60), (-40, 63), (-32, 68), (-22, 70), (-20, 76), (-25, 80),
     (-40, 82), (-55, 80), (-58, 76), (-55, 70), (-52, 64)],
]


def draw_world_map(cv, x, y, w, h, land, water, grid):
    cv.rect(D(x), D(y), D(w), D(h), water)
    for lon in range(-150, 181, 30):
        gx = x + w * (lon + 180) / 360
        cv.line(D(gx), D(y), D(gx), D(y + h), grid, thick=1)
    for lat in range(-60, 76, 30):
        gy = y + h * (75 - lat) / 150
        cv.line(D(x), D(gy), D(x + w), D(gy), grid, thick=1)
    for poly in CONTINENTS:
        pts = [(D(x + w * (lon + 180) / 360), D(y + h * (75 - lat) / 150))
               for lon, lat in poly]
        cv.poly(pts, land)


def map_point(x, y, w, h, lon, lat):
    return (x + w * (lon + 180) / 360, y + h * (75 - lat) / 150)
