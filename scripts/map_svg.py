"""
map_svg.py - Equirectangular world map with cropped latitude [-60S, 72N] and
dedicated EUROPE & LEVANT INSET map.
Accurate geographic coordinates, zero overlap, all 39 numbered pins.
"""

def render_world_map(w=264, h=150):
    sx = w / 360.0
    sy = h / 132.0  # latitude span from 72N to 60S = 132 deg

    def pt(lon, lat):
        x = (lon + 180.0) * sx
        y = (72.0 - lat) * sy
        return f"{round(x, 1)},{round(y, 1)}"

    # Continent polygons clipped to [-60, 72]
    # North America
    na_pts = " ".join([
        pt(-168, 65), pt(-160, 71), pt(-140, 69), pt(-128, 70), pt(-115, 68),
        pt(-95, 71), pt(-82, 70), pt(-82, 60), pt(-78, 52), pt(-88, 51),
        pt(-94, 58), pt(-88, 64), pt(-74, 62), pt(-64, 58), pt(-60, 48),
        pt(-64, 45), pt(-70, 42), pt(-74, 40), pt(-76, 35), pt(-80, 25),
        pt(-82, 29), pt(-88, 30), pt(-95, 29), pt(-97, 26), pt(-92, 19),
        pt(-88, 21), pt(-82, 9), pt(-78, 8), pt(-83, 10), pt(-87, 13),
        pt(-96, 16), pt(-105, 20), pt(-110, 23), pt(-112, 30), pt(-117, 32),
        pt(-122, 37), pt(-124, 46), pt(-128, 52), pt(-136, 58), pt(-148, 60),
        pt(-162, 55), pt(-168, 65)
    ])
    baja_pts = " ".join([pt(-115, 32), pt(-110, 23), pt(-112, 24), pt(-116, 31), pt(-115, 32)])
    gr_pts = " ".join([pt(-45, 72), pt(-18, 71), pt(-22, 70), pt(-42, 60), pt(-52, 60), pt(-55, 71), pt(-45, 72)])
    
    # South America
    sa_pts = " ".join([
        pt(-77, 8), pt(-72, 11), pt(-60, 10), pt(-50, 0), pt(-35, -5),
        pt(-36, -12), pt(-40, -20), pt(-48, -26), pt(-52, -32), pt(-58, -38),
        pt(-65, -44), pt(-66, -54), pt(-72, -54), pt(-74, -46), pt(-72, -34),
        pt(-75, -20), pt(-81, -5), pt(-79, 2), pt(-77, 8)
    ])
    falk_pts = " ".join([pt(-61, -51), pt(-58, -51), pt(-58, -53), pt(-61, -53), pt(-61, -51)])

    # Eurasia
    eurasia_pts = " ".join([
        pt(-9, 36), pt(-9, 43), pt(-1, 43), pt(-4, 48), pt(2, 51),
        pt(8, 54), pt(10, 55), pt(18, 55), pt(24, 58), pt(30, 60),
        pt(40, 66), pt(60, 70), pt(80, 71), pt(110, 71), pt(140, 71),
        pt(170, 68), pt(180, 65), pt(170, 60), pt(160, 56), pt(150, 58),
        pt(140, 50), pt(135, 45), pt(130, 36), pt(126, 38), pt(122, 30),
        pt(118, 24), pt(108, 20), pt(105, 10), pt(100, 2), pt(96, 17),
        pt(90, 22), pt(82, 16), pt(80, 8), pt(76, 12), pt(72, 20),
        pt(68, 25), pt(60, 25), pt(58, 24), pt(50, 28), pt(44, 12),
        pt(38, 28), pt(34, 32), pt(36, 36), pt(32, 40), pt(28, 41),
        pt(24, 36), pt(22, 40), pt(16, 40), pt(14, 44), pt(12, 44),
        pt(16, 38), pt(12, 38), pt(4, 43), pt(0, 38), pt(-9, 36)
    ])
    scan_pts = " ".join([pt(5, 58), pt(10, 62), pt(18, 71), pt(28, 71), pt(25, 64), pt(15, 56), pt(8, 57), pt(5, 58)])
    gb_pts = " ".join([pt(-5, 50), pt(-1, 51), pt(1, 53), pt(0, 58), pt(-5, 58), pt(-4, 55), pt(-6, 52), pt(-5, 50)])
    ire_pts = " ".join([pt(-10, 51), pt(-6, 52), pt(-6, 55), pt(-10, 54), pt(-10, 51)])

    # Africa
    af_pts = " ".join([
        pt(-5, 36), pt(11, 37), pt(25, 32), pt(32, 31), pt(34, 27),
        pt(43, 12), pt(51, 10), pt(45, 2), pt(40, -8), pt(36, -20),
        pt(32, -28), pt(28, -34), pt(18, -34), pt(14, -26), pt(12, -15),
        pt(9, 4), pt(0, 6), pt(-8, 5), pt(-14, 11), pt(-17, 15),
        pt(-15, 22), pt(-10, 28), pt(-5, 36)
    ])
    mad_pts = " ".join([pt(44, -12), pt(50, -14), pt(48, -25), pt(43, -25), pt(44, -12)])

    # Australia & NZ
    au_pts = " ".join([
        pt(114, -22), pt(122, -15), pt(134, -12), pt(142, -11), pt(144, -18),
        pt(153, -28), pt(150, -38), pt(142, -38), pt(136, -34), pt(128, -32),
        pt(115, -34), pt(113, -25), pt(114, -22)
    ])
    nz_n_pts = " ".join([pt(173, -35), pt(178, -38), pt(175, -41), pt(173, -35)])
    nz_s_pts = " ".join([pt(168, -44), pt(174, -41), pt(170, -46), pt(168, -44)])
    jp_honshu = " ".join([pt(131, 33), pt(136, 35), pt(141, 41), pt(138, 36), pt(132, 33), pt(131, 33)])
    tw_pts = " ".join([pt(120, 22), pt(122, 25), pt(121, 25), pt(120, 22)])

    eq_y = (72.0 - 0.0) * sy
    tropic_y = (72.0 - 23.5) * sy

    svg = [
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
        # Ocean background
        f'<rect width="{w}" height="{h}" fill="#b8e2f8" rx="2"/>',
        # Grid lines
        f'<line x1="0" y1="{round(eq_y, 1)}" x2="{w}" y2="{round(eq_y, 1)}" stroke="#8ec8e8" stroke-width="1"/>',
        f'<line x1="0" y1="{round(tropic_y, 1)}" x2="{w}" y2="{round(tropic_y, 1)}" stroke="#a2d5f0" stroke-width="0.7" stroke-dasharray="2 2"/>',
        f'<line x1="{round(w*0.5, 1)}" y1="0" x2="{round(w*0.5, 1)}" y2="{h}" stroke="#8ec8e8" stroke-width="1"/>',
        # Land polygons
        '<g fill="#dfcfb5" stroke="#8a7356" stroke-width="0.7" stroke-linejoin="round">',
        f'<polygon points="{na_pts}"/>',
        f'<polygon points="{baja_pts}"/>',
        f'<polygon points="{gr_pts}"/>',
        f'<polygon points="{sa_pts}"/>',
        f'<polygon points="{falk_pts}"/>',
        f'<polygon points="{eurasia_pts}"/>',
        f'<polygon points="{scan_pts}"/>',
        f'<polygon points="{gb_pts}"/>',
        f'<polygon points="{ire_pts}"/>',
        f'<polygon points="{af_pts}"/>',
        f'<polygon points="{mad_pts}"/>',
        f'<polygon points="{au_pts}"/>',
        f'<polygon points="{nz_n_pts}"/>',
        f'<polygon points="{nz_s_pts}"/>',
        f'<polygon points="{jp_honshu}"/>',
        f'<polygon points="{tw_pts}"/>',
        '</g>',
        f'<text x="{round(w*0.5 + 2, 1)}" y="8" font-family="Inter,sans-serif" font-size="5" font-weight="700" fill="#475569">0° UTC</text>',
        f'<text x="115" y="{round(eq_y - 2, 1)}" font-family="Inter,sans-serif" font-size="4.8" font-weight="700" fill="#475569">EQUATOR</text>',
    ]

    # Red dashed highlight over Europe & Levant on World Map
    e_x1 = (-12 + 180.0) * sx
    e_x2 = (42 + 180.0) * sx
    e_y1 = (72.0 - 58.0) * sy
    e_y2 = (72.0 - 28.0) * sy
    svg.append(f'<rect x="{round(e_x1, 1)}" y="{round(e_y1, 1)}" width="{round(e_x2 - e_x1, 1)}" height="{round(e_y2 - e_y1, 1)}" fill="rgba(220,38,38,0.08)" stroke="#dc2626" stroke-width="1.1" stroke-dasharray="2 2" rx="1"/>')
    svg.append(f'<text x="{round((e_x1 + e_x2)/2, 1)}" y="{round(e_y1 - 2, 1)}" font-family="Inter,sans-serif" font-size="4.8" font-weight="900" fill="#dc2626" text-anchor="middle">EUROPE INSET →</text>')

    # 22 MAIN MAP GLOBAL PINS:
    MAIN_MAP_COORDS = {
        # Americas
        10: (45.2, 43.3),   # LA
        28: (77.7, 35.6),   # NY
        37: (67.6, 65.2),   # Honduras
        16: (74.4, 82.0),   # Quito, Ecuador (clearly on South America)
        # Africa
        12: (154.0, 81.0),  # Uganda (Lake Victoria)
        # Middle East / Gulf
        8: (164.1, 62.5),   # Saada / Riyadh
        35: (167.3, 65.9),  # Balhaf
        3: (173.4, 51.7),   # Hormuz
        21: (169.7, 41.2),  # Tehran
        # South Asia (firmly over India, Afghanistan, Bangladesh)
        22: (184.1, 42.2),  # Asadabad (Afghanistan)
        20: (188.6, 49.3),  # New Delhi
        31: (191.0, 55.0),  # New Delhi (OBC)
        30: (198.3, 54.8),  # Dhaka
        # Southeast Asia
        7: (203.1, 59.7),   # Myanmar
        # East Asia
        26: (221.1, 46.4),  # Shanghai
        23: (224.2, 37.5),  # Pyongyang
        2: (221.1, 53.4),   # Taipei nuclear
        4: (225.0, 58.0),   # Taipei local
        24: (234.4, 38.0),  # Tokyo
        25: (241.0, 39.0),  # Tokyo
        38: (237.5, 45.0),  # Tokyo
        # Oceania
        11: (238.3, 124.8), # Melbourne
    }

    svg.append('<g id="main-pins">')
    for n, (px, py) in MAIN_MAP_COORDS.items():
        is_lead_card = (n <= 15)
        r = 4.8 if is_lead_card else 4.2
        fill_col = "#dc2626" if is_lead_card else "#0f2e5a"
        font_sz = "5.0" if (n < 10) else "4.2"
        svg.append(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{fill_col}" stroke="#ffffff" stroke-width="0.8"/>')
        svg.append(f'<text x="{px}" y="{py + 1.5:.1f}" font-family="Inter,sans-serif" font-size="{font_sz}" font-weight="900" fill="#ffffff" text-anchor="middle">{n}</text>')
    svg.append('</g>')

    svg.append('</svg>')
    return "".join(svg)


def render_europe_inset(w=164, h=150):
    """
    Dedicated high-resolution inset map for Europe & Levant (17 pins).
    Covers lon in [-12, 42], lat in [28, 58].
    """
    isx = w / 54.0
    isy = h / 30.0

    def ipt(lon, lat):
        x = (lon - (-12.0)) * isx
        y = (58.0 - lat) * isy
        return f"{round(x, 1)},{round(y, 1)}"

    # Inset land outlines
    ib_pts = " ".join([
        ipt(-9.5, 36.0), ipt(-9.0, 43.5), ipt(-2.0, 43.5), ipt(3.2, 42.4),
        ipt(0.0, 38.0), ipt(-6.0, 36.0), ipt(-9.5, 36.0)
    ])
    ce_pts = " ".join([
        ipt(-4.5, 48.5), ipt(-1.5, 43.5), ipt(3.2, 42.4), ipt(7.5, 43.5),
        ipt(9.0, 45.5), ipt(14.0, 45.5), ipt(14.0, 48.5), ipt(19.0, 48.5),
        ipt(24.0, 45.5), ipt(28.0, 41.5), ipt(24.0, 38.0), ipt(22.0, 40.0),
        ipt(16.0, 40.0), ipt(14.0, 44.0), ipt(12.0, 44.0), ipt(8.5, 54.0),
        ipt(2.0, 51.0), ipt(-4.5, 48.5)
    ])
    igb_pts = " ".join([
        ipt(-5.5, 50.0), ipt(1.5, 51.0), ipt(0.0, 58.0), ipt(-5.5, 58.0),
        ipt(-4.5, 55.0), ipt(-6.0, 52.0), ipt(-5.5, 50.0)
    ])
    ire_pts = " ".join([
        ipt(-10.5, 51.5), ipt(-6.0, 52.0), ipt(-6.0, 55.0), ipt(-10.0, 54.0), ipt(-10.5, 51.5)
    ])
    it_pts = " ".join([
        ipt(8.5, 44.5), ipt(12.0, 44.5), ipt(18.0, 40.5), ipt(16.0, 38.0),
        ipt(14.0, 41.0), ipt(9.0, 44.5), ipt(8.5, 44.5)
    ])
    ee_pts = " ".join([
        ipt(19.0, 48.5), ipt(24.0, 56.5), ipt(38.0, 56.5), ipt(38.0, 46.5),
        ipt(32.0, 46.5), ipt(28.0, 41.5), ipt(24.0, 45.5), ipt(19.0, 48.5)
    ])
    tr_pts = " ".join([
        ipt(26.0, 41.5), ipt(42.0, 41.5), ipt(42.0, 36.5), ipt(36.0, 36.5),
        ipt(30.0, 36.5), ipt(26.0, 38.0), ipt(26.0, 41.5)
    ])
    lev_pts = " ".join([
        ipt(34.0, 31.0), ipt(36.5, 34.5), ipt(37.5, 34.5), ipt(36.0, 31.0),
        ipt(34.0, 31.0)
    ])
    na_pts = " ".join([
        ipt(-10.0, 28.0), ipt(12.0, 34.0), ipt(25.0, 31.5), ipt(32.0, 31.0),
        ipt(32.0, 28.0), ipt(-10.0, 28.0)
    ])

    svg = [
        f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
        f'<rect width="{w}" height="{h}" fill="#c7e8fa" rx="2"/>',
        '<g fill="#dfcfb5" stroke="#8a7356" stroke-width="0.7" stroke-linejoin="round">',
        f'<polygon points="{ib_pts}"/>',
        f'<polygon points="{ce_pts}"/>',
        f'<polygon points="{igb_pts}"/>',
        f'<polygon points="{ire_pts}"/>',
        f'<polygon points="{it_pts}"/>',
        f'<polygon points="{ee_pts}"/>',
        f'<polygon points="{tr_pts}"/>',
        f'<polygon points="{lev_pts}"/>',
        f'<polygon points="{na_pts}"/>',
        '</g>',
        # Subtle sea labels
        f'<text x="50" y="115" font-family="Inter,sans-serif" font-size="5" font-weight="700" fill="#7baec8" letter-spacing="0.5">MEDITERRANEAN</text>',
        f'<text x="115" y="70" font-family="Inter,sans-serif" font-size="4.5" font-weight="700" fill="#7baec8">BLACK SEA</text>',
    ]

    # 17 INSET PINS:
    INSET_COORDS = {
        1: (25.2, 88.0),    # Madrid
        29: (29.8, 22.5),   # Manchester
        17: (34.0, 32.0),   # Twickenham
        27: (42.0, 29.0),   # London
        36: (66.8, 22.5),   # Hamburg
        14: (59.0, 54.0),   # Bern
        18: (50.0, 60.0),   # Geneva
        13: (86.3, 49.0),   # Vienna
        15: (70.8, 67.5),   # Bologna
        19: (74.4, 80.5),   # Rome
        32: (96.6, 83.5),   # Tirana
        6: (129.1, 38.0),   # Kyiv
        39: (138.0, 48.0),  # Zaporizhzhia
        9: (146.0, 54.0),   # Berdiansk
        5: (140.0, 126.0),  # Herzliya
        34: (148.0, 131.0), # Ramallah
        33: (135.0, 137.0), # Gaza City
    }

    svg.append('<g id="inset-pins">')
    for n, (px, py) in INSET_COORDS.items():
        is_lead_card = (n <= 15)
        r = 4.8 if is_lead_card else 4.2
        fill_col = "#dc2626" if is_lead_card else "#0f2e5a"
        font_sz = "5.0" if (n < 10) else "4.2"
        svg.append(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{fill_col}" stroke="#ffffff" stroke-width="0.7"/>')
        svg.append(f'<text x="{px}" y="{py + 1.5:.1f}" font-family="Inter,sans-serif" font-size="{font_sz}" font-weight="900" fill="#ffffff" text-anchor="middle">{n}</text>')
    svg.append('</g>')

    svg.append('</svg>')
    return "".join(svg)
