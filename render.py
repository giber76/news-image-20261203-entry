#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page (1024x1024 PNG).

Fresh renderer written 2026-12-03 for news-image-20261203. Draws everything
with Pillow from the story list below; no network, no randomness, so two runs
produce identical bytes. Stories verified against world wires on 3 Dec 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
NAVY_LT = (38, 55, 92)
RED = (178, 34, 34)
RED_DK = (140, 24, 24)
BLUE = (24, 84, 134)
BLUE_LT = (214, 230, 240)
GREY = (90, 90, 86)
RULE = (180, 172, 155)
MAP_BG = (232, 238, 244)
LAND = (58, 74, 96)
GOLD = (212, 175, 55)

FD = "/usr/share/fonts/truetype/dejavu/"
F_SERIF_B = FD + "DejaVuSerif-Bold.ttf"
F_SERIF = FD + "DejaVuSerif.ttf"
F_SANS = FD + "DejaVuSans.ttf"
F_SANS_B = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by measured width."""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_train_scene(d, x, y, w, h):
    """Stylised armoured train arriving under a gold star, on deep red."""
    d.rectangle([x, y, x + w, y + h], fill=RED_DK)
    # sky glow bands
    for i in range(5):
        d.rectangle([x, y + i * h // 5, x + w, y + (i + 1) * h // 5],
                    fill=(RED_DK[0] + i * 6, RED_DK[1] + i * 2, RED_DK[2] + i * 2))
    # gold star
    cx, cy, r = x + w - 52, y + 34, 20
    pts = []
    import math
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=GOLD)
    # distant skyline
    d.rectangle([x + 18, y + h - 58, x + 58, y + h - 34], fill=(120, 20, 20))
    d.rectangle([x + 66, y + h - 70, x + 96, y + h - 34], fill=(120, 20, 20))
    d.rectangle([x + 104, y + h - 50, x + 150, y + h - 34], fill=(120, 20, 20))
    # train body
    ty = y + h - 46
    d.rectangle([x + 30, ty, x + w - 30, ty + 26], fill=(245, 240, 225))
    d.rectangle([x + 30, ty, x + w - 30, ty + 7], fill=(20, 33, 61))
    for wx in range(x + 48, x + w - 46, 34):
        d.rectangle([wx, ty + 11, wx + 20, ty + 20], fill=(20, 33, 61))
    # wheels + rail
    for wx in range(x + 52, x + w - 40, 44):
        d.ellipse([wx - 7, ty + 26, wx + 7, ty + 40], fill=(22, 22, 22))
    d.rectangle([x, ty + 40, x + w, ty + 44], fill=(22, 22, 22))
    # smoke puffs
    for i, (sx, sy, sr) in enumerate([(x + 52, y + 16, 9), (x + 66, y + 8, 7), (x + 80, y + 14, 6)]):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(235, 225, 210))


def draw_wave_scene(d, x, y, w, h):
    """Stylised tsunami wave on deep blue."""
    d.rectangle([x, y, x + w, y + h], fill=BLUE)
    for i in range(4):
        yy = y + 10 + i * 12
        d.arc([x - 20, yy, x + w // 2, yy + 44], 180, 360, fill=(255, 255, 255), width=4)
        d.arc([x + w // 3, yy + 6, x + w + 20, yy + 50], 180, 360, fill=(190, 220, 235), width=3)
    # warning triangle
    cx, cy = x + w - 46, y + h // 2
    d.polygon([(cx, cy - 26), (cx - 24, cy + 18), (cx + 24, cy + 18)], fill=(255, 196, 0),
              outline=(22, 22, 22))
    d.rectangle([cx - 2, cy - 12, cx + 2, cy + 4], fill=(22, 22, 22))
    d.ellipse([cx - 2, cy + 8, cx + 2, cy + 12], fill=(22, 22, 22))


# --- continent outlines (lon, lat), equirectangular -------------------------
N_AMERICA = [(-168, 66), (-156, 71), (-140, 70), (-128, 71), (-115, 68), (-100, 68),
             (-90, 66), (-82, 66), (-76, 62), (-70, 58), (-65, 60), (-60, 55),
             (-55, 52), (-60, 47), (-65, 44), (-70, 42), (-75, 35), (-80, 32),
             (-81, 26), (-84, 30), (-90, 21), (-95, 19), (-97, 16), (-92, 14),
             (-86, 12), (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-97, 16),
             (-105, 20), (-110, 23), (-114, 28), (-120, 34), (-124, 40),
             (-124, 48), (-130, 54), (-140, 60), (-150, 60), (-158, 58),
             (-165, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
             (-20, 74), (-25, 76), (-35, 77), (-55, 76), (-58, 70), (-58, 64)]
S_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
             (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
             (-68, -55), (-66, -55), (-68, -50), (-65, -45), (-62, -41),
             (-58, -34), (-52, -32), (-48, -28), (-41, -23), (-35, -18),
             (-35, -9), (-40, -3), (-44, -2), (-50, 0), (-53, 4), (-58, 6),
             (-62, 9), (-68, 11), (-72, 12), (-76, 10), (-79, 9)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50), (0, 51),
           (3, 53), (8, 57), (5, 60), (10, 59), (12, 56), (18, 56), (21, 55),
           (24, 58), (21, 60), (28, 62), (30, 60), (24, 65), (18, 69), (12, 71),
           (18, 71), (25, 71), (30, 70), (40, 68), (50, 69), (60, 69), (70, 72),
           (80, 73), (90, 75), (100, 76), (110, 74), (120, 73), (130, 72),
           (140, 72), (150, 72), (160, 70), (170, 70), (178, 65), (170, 66),
           (162, 60), (158, 62), (150, 60), (142, 55), (142, 50), (140, 46),
           (135, 44), (130, 42), (126, 40), (122, 38), (120, 35), (122, 30),
           (120, 25), (114, 22), (110, 21), (108, 18), (106, 20), (109, 13),
           (107, 11), (105, 10), (103, 7), (104, 2), (103, -2), (100, -5),
           (100, 8), (98, 10), (97, 16), (94, 17), (92, 16), (91, 22), (88, 22),
           (84, 18), (80, 13), (80, 8), (77, 8), (76, 15), (72, 20), (70, 23),
           (66, 25), (61, 25), (57, 26), (54, 27), (50, 29), (48, 30), (44, 30),
           (40, 32), (36, 33), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40),
           (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36),
           (-10, 36)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-5, 50)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
          (-8, 5), (-4, 5), (6, 4), (9, 4), (14, 8), (18, 6), (22, 4), (26, 2),
          (30, -1), (33, -4), (36, -6), (40, -10), (40, -15), (36, -20),
          (35, -25), (32, -29), (28, -33), (20, -35), (18, -32), (15, -27),
          (12, -18), (13, -12), (9, -1), (9, 4), (6, 4), (0, 6), (-8, 5),
          (-13, 8), (-17, 12), (-16, 16), (-16, 20), (-14, 24), (-10, 29),
          (-6, 35)]
MADAGASCAR = [(44, -12), (47, -15), (50, -17), (48, -22), (44, -25),
              (43, -20), (44, -12)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (144, 44),
         (142, 45), (140, 41), (137, 37), (133, 34), (130, 31)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
             (132, -12), (130, -13), (126, -14), (122, -17), (117, -20),
             (113, -22)]
NZ = [(167, -45), (170, -43), (174, -41), (176, -38), (174, -35), (172, -41),
      (167, -45)]
CONTINENTS = [N_AMERICA, GREENLAND, S_AMERICA, EURASIA, UK, AFRICA,
              MADAGASCAR, JAPAN, AUSTRALIA, NZ]

# (lon, lat, label or None, label placement) — story locations on the map
MAP_PINS = [
    (-165, 55, "ALEUTIANS", "r"),
    (-100, 19, "MEXICO", "l"),
    (35, 33, "LEBANON", "r"),
    (47, 25, "RIYADH", "below"),
    (10, 52, "BERLIN", "above"),
    (116, 40, "BEIJING", "r"),
    (-95, 41, "OMAHA", "l"),
]

BRIEFS_LEFT = [
    ("MEXICO", "6.8 quake shakes south", "Magnitude 6.8 tremor rattles southern Mexico, felt in the capital."),
    ("GAZA", "Strike kills two MSF staff", "Israeli strike hits a Gaza clinic; two Doctors Without Borders staff dead."),
    ("WASHINGTON", "Iran 'used Starlink' in attacks", "Post: Iran used SpaceX Starlink satellites in attacks on US forces."),
    ("SPACE", "China tested orbital weapon", "Beijing tested an in-orbit space weapon in October, Pentagon confirms."),
    ("TECH", "OpenAI countersues Apple", "OpenAI alleges trade-secret theft in a countersuit against Apple."),
    ("USA", "Air Force cloud breached", "Hackers breach the US Air Force's Cloud One computing platform."),
    ("USA", "Hasan execution halted", "Federal judge temporarily halts the Nidal Hasan firing-squad execution."),
    ("MYANMAR", "Bus crash kills 24", "Bus crash kills at least 24, including students and staff."),
    ("SAUDI ARABIA", "Blast rocks Riyadh", "Loud boom heard in Riyadh; smoke seen rising over central Olaya."),
    ("GERMANY", "€6.7bn space defence plan", "Berlin plans a €6.7 billion package to defend space assets."),
    ("TECH", "Nvidia chief on the Hill", "Jensen Huang faces lawmakers over how AI chips reached China."),
    ("SYRIA", "Trump clears US military aid", "President clears Syria to receive US military assistance."),
    ("SUDAN", "UAE quits peace group", "UAE pulls out of the Sudan peace group as efforts to end the war falter."),
]
BRIEFS_RIGHT = [
    ("FALKLANDS", "Oil drilling goes ahead", "Tribunal rejects Argentina's bid to halt UK-led drilling near the islands."),
    ("WEST BANK", "Settlers torch churches", "Israeli settlers set fire to churches in the occupied West Bank."),
    ("WEST BANK", "Army razes settler outposts", "Troops demolish six settler outposts in a rare crackdown on violence."),
    ("SPORT", "Sinner faces knee surgery", "Jannik Sinner to undergo knee surgery; Australian Open in doubt."),
    ("CULTURE", "Pantone picks 'Aqua Splash'", "Pantone names Aqua Splash its Colour of the Year for 2027."),
    ("BANGLADESH", "Hasina sets return date", "Ousted leader Sheikh Hasina sets 16 December for her return home."),
    ("SENEGAL", "TikTok pressed on boats", "Senegal asks TikTok to remove migrant-boat content amid deaths at sea."),
    ("UKRAINE", "Russia 'struggling' — NATO", "NATO: Russia faltering on the front lines, hitting Ukrainian cities."),
    ("LEBANON", "Hezbollah protests, night two", "Hezbollah supporters protest in Beirut for a second evening."),
    ("MEXICO", "Protests at electoral body", "Lawmakers camp inside the electoral authority; marches planned."),
    ("AFRICA", "Famine warning: millions at risk", "UN warns of famine in Somalia, South Sudan and Sudan."),
    ("YEMEN", "War fuels record hunger", "Renewed war triggers record hunger and mass displacement."),
    ("OBITUARIES", "Two giants mourned this week", "Tributes for Warren Buffett, 96, and Michael Caine, 93, who died on Tuesday."),
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_mast = font(F_SERIF_B, 46)
    f_date = font(F_SANS_B, 21)
    f_kick = font(F_SANS_B, 13)
    f_h1 = font(F_SERIF_B, 31)
    f_h2 = font(F_SERIF_B, 22)
    f_h3 = font(F_SERIF_B, 20)
    f_dek = font(F_SANS, 15)
    f_tag = font(F_SANS_B, 11)
    f_head = font(F_SANS_B, 15)
    f_body = font(F_SANS, 13)
    f_small = font(F_SANS, 11)
    f_map = font(F_SANS_B, 10)

    # ---- masthead ---------------------------------------------------------
    d.rectangle([0, 0, W, 90], fill=NAVY)
    d.text((24, 20), "THE WORLD IN ONE DAY", font=f_mast, fill=(247, 243, 234))
    d.text((24, 68), "THE DAY'S NEWS  •  ONE PAGE  •  29 STORIES",
           font=f_kick, fill=(180, 195, 220))
    date_txt = "THURSDAY"
    dw = d.textlength(date_txt, font=f_date)
    d.text((W - 24 - dw, 16), date_txt, font=f_date, fill=(255, 255, 255))
    date2 = "3 DECEMBER 2026"
    dw2 = d.textlength(date2, font=f_date)
    d.text((W - 24 - dw2, 42), date2, font=f_date, fill=(212, 175, 55))
    d.rectangle([0, 90, W, 94], fill=RED)

    # ---- lead: Kim in Beijing --------------------------------------------
    lx, ly, lw = 24, 106, 592
    draw_train_scene(d, lx, ly, lw, 96)
    d.text((lx, ly + 104), "KIM JONG UN IN BEIJING", font=f_h1, fill=INK)
    d.rectangle([lx, ly + 142, lx + 64, ly + 146], fill=RED)
    dek = ("North Korea's leader arrives by armoured train for a first state "
           "visit at Xi Jinping's invitation — a show of unity as tensions "
           "with Washington grow.")
    y = ly + 154
    for ln in wrap(d, dek, f_dek, lw):
        d.text((lx, y), ln, font=f_dek, fill=(40, 40, 40))
        y += 20
    d.text((lx, ly + 214), "ASIA  •  STATE VISIT", font=f_kick, fill=RED)

    # ---- right column mini-leads ------------------------------------------
    rx, rw = 630, 370
    draw_wave_scene(d, rx, ly, rw, 50)
    d.text((rx, ly + 56), "7.5 QUAKE OFF ALASKA", font=f_h2, fill=INK)
    d.text((rx, ly + 84), "Tsunami warning issued after the powerful quake.", font=f_dek, fill=(40, 40, 40))
    d.text((rx, ly + 106), "AMERICAS  •  NATURAL DISASTER", font=f_kick, fill=BLUE)
    d.line([rx, ly + 126, rx + rw, ly + 126], fill=RULE, width=1)
    d.text((rx, ly + 134), "UN: ISRAEL COMMITTED", font=f_h3, fill=INK)
    d.text((rx, ly + 158), "WAR CRIMES IN LEBANON", font=f_h3, fill=INK)
    dek2 = ("UN investigators say Israeli forces may have broken international "
            "law in the recent Lebanon conflict.")
    y = ly + 184
    for ln in wrap(d, dek2, f_dek, rw):
        d.text((rx, y), ln, font=f_dek, fill=(40, 40, 40))
        y += 20

    # ---- map strip ---------------------------------------------------------
    mx, my, mw, mh = 24, 344, 976, 148
    d.rectangle([mx, my, mx + mw, my + mh], fill=MAP_BG)
    d.rectangle([mx, my, mx + mw, my + mh], outline=RULE, width=1)
    d.text((mx + 10, my + 6), "WHERE THE DAY HAPPENED", font=f_kick, fill=NAVY)

    def proj(lon, lat):
        px = mx + 8 + (lon + 180) / 360.0 * (mw - 16)
        py = my + 24 + (78 - lat) / 138.0 * (mh - 30)
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=LAND)
    for lon, lat, label, side in MAP_PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=(255, 255, 255), width=1)
        if not label:
            continue
        tw = d.textlength(label, font=f_map)
        if side == "r":
            tx, ty = min(px + 8, mx + mw - tw - 4), py - 5
        elif side == "l":
            tx, ty = max(px - 8 - tw, mx + 4), py - 5
        elif side == "above":
            tx, ty = max(min(px - tw / 2, mx + mw - tw - 4), mx + 4), py - 17
        else:  # below
            tx, ty = max(min(px - tw / 2, mx + mw - tw - 4), mx + 4), py + 7
        d.text((tx, ty), label, font=f_map, fill=RED_DK)

    # ---- briefs ------------------------------------------------------------
    by = 506
    d.text((24, by), "THE DAY IN BRIEF", font=f_h2, fill=NAVY)
    d.text((24, by + 28), "Every story that mattered — across regions and fields.",
           font=f_small, fill=GREY)
    d.line([24, by + 52, 1000, by + 52], fill=NAVY, width=2)
    col_w, row_h = 478, 32
    top = by + 62
    for col_x, items in ((24, BRIEFS_LEFT), (522, BRIEFS_RIGHT)):
        y = top
        for tag, head, body in items:
            tag_w = d.textlength(tag, font=f_tag) + 10
            d.rectangle([col_x, y + 1, col_x + tag_w, y + 15], fill=NAVY)
            d.text((col_x + 5, y + 3), tag, font=f_tag, fill=(255, 255, 255))
            d.text((col_x + tag_w + 7, y), head, font=f_head, fill=INK)
            d.text((col_x, y + 18), body, font=f_body, fill=(60, 60, 60))
            y += row_h

    # ---- footer ------------------------------------------------------------
    d.line([24, 992, 1000, 992], fill=RULE, width=1)
    d.text((24, 1000), "Compiled from world wires  •  Thursday 3 December 2026  •  All events reported on the day",
           font=f_small, fill=GREY)
    d.text((880, 1000), "PAGE 1 OF 1", font=f_small, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    render()
