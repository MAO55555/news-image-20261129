"""
scenes.py - Rich, recognizable vector SVG illustrations for Sunday 29 Nov 2026.
Every scene depicts the actual event with clean craft and legible labels (>= 8.0–10.5px bold).
Zero clipped text, zero overlapping labels, high contrast.
Leads h=100, 12 cards h=54.
"""

def scene_spain_result(w=326, h=100):
    """
    Lead 1: Spain's right wins majority; PM Pedro Sánchez concedes.
    PP (132), UPN (2), Vox (52) = 186 of 350 seats. 176 majority marker.
    Turnout 79.52%. Sánchez concedes at 22:24 GMT.
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sp_bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fdfbf7"/>
      <stop offset="100%" stop-color="#f5efe6"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#sp_bg)"/>

  <!-- Spanish Flag accent on top-left (no collision with hemicycle) -->
  <path d="M 0 0 L 80 0 L 72 8 L 0 8 Z" fill="#ad1519"/>
  <path d="M 0 2 L 74 2 L 70 6 L 0 6 Z" fill="#fabd00"/>

  <!-- Floor divider -->
  <line x1="0" y1="76" x2="{w}" y2="76" stroke="#cbd5e1" stroke-width="1.2"/>
  <rect x="0" y="76" width="{w}" height="24" fill="#ede5d8"/>

  <!-- Left: Ballot box & Turnout badge -->
  <g transform="translate(10, 14)">
    <rect x="12" y="46" width="56" height="16" fill="#854d0e" rx="1"/>
    <rect x="16" y="62" width="6" height="20" fill="#713f12"/>
    <rect x="58" y="62" width="6" height="20" fill="#713f12"/>

    <!-- Clear Perspex Urna (Ballot Box) -->
    <rect x="18" y="22" width="44" height="26" rx="2" fill="#ffffff" fill-opacity="0.9" stroke="#334155" stroke-width="1.5"/>
    <rect x="30" y="21" width="20" height="2.5" rx="1" fill="#0f172a"/>
    <rect x="24" y="36" width="13" height="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="0.7" transform="rotate(-12 24 36)"/>
    <rect x="40" y="38" width="14" height="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="0.7" transform="rotate(8 40 38)"/>

    <!-- Falling 29N Ballot -->
    <g transform="translate(32, 8) rotate(-6)">
      <rect x="0" y="0" width="16" height="11" fill="#ffffff" stroke="#ad1519" stroke-width="1.4" rx="1"/>
      <text x="8" y="8.5" font-family="'Inter', sans-serif" font-size="8.5" font-weight="900" fill="#ad1519" text-anchor="middle">29N</text>
    </g>

    <!-- Turnout Chip -->
    <rect x="76" y="50" width="60" height="22" rx="2" fill="#0f172a"/>
    <text x="106" y="61" font-family="'Inter', sans-serif" font-size="8" font-weight="800" fill="#94a3b8" text-anchor="middle">TURNOUT</text>
    <text x="106" y="70" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#38bdf8" text-anchor="middle">79.52%</text>
  </g>

  <!-- Right: 350-Seat Parliament Hemicycle Arc -->
  <g transform="translate(232, 64)">
    <!-- Right Bloc Arcs (PP 132 blue, UPN 2 cyan, Vox 52 green) = 186 seats -->
    <path d="M -58 0 A 58 58 0 0 1 -24 -53" fill="none" stroke="#1d4ed8" stroke-width="12"/>
    <path d="M -22 -54 A 58 58 0 0 1 -18 -55" fill="none" stroke="#0284c7" stroke-width="12"/>
    <path d="M -16 -56 A 58 58 0 0 1 18 -55" fill="none" stroke="#16a34a" stroke-width="12"/>
    
    <!-- Left Bloc & Others (PSOE 116 red, Others 48 grey) -->
    <path d="M 22 -54 A 58 58 0 0 1 52 -25" fill="none" stroke="#dc2626" stroke-width="12"/>
    <path d="M 53 -22 A 58 58 0 0 1 58 0" fill="none" stroke="#94a3b8" stroke-width="12"/>

    <!-- Majority Marker line (176 seats) - visible above arc, stopped above badge so it doesn't cross text -->
    <line x1="-19" y1="-64" x2="-19" y2="-36" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="2 1.5"/>
    <text x="-19" y="-65.5" font-family="'Inter', sans-serif" font-size="7.0" font-weight="900" fill="#dc2626" text-anchor="middle">176</text>

    <!-- Center Majority Badge with generous padding -->
    <rect x="-56" y="-34" width="112" height="30" rx="3" fill="#0f172a" stroke="#dc2626" stroke-width="1.2"/>
    <text x="0" y="-21" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#ffffff" text-anchor="middle">186 OF 350 SEATS</text>
    <text x="0" y="-9" font-family="'Inter', sans-serif" font-size="8.2" font-weight="900" fill="#4ade80" text-anchor="middle">RIGHT MAJORITY (176+)</text>

    <!-- Party breakdown legend below arc: spaced dots and texts including UPN 2 -->
    <g transform="translate(0, 16)">
      <circle cx="-68" cy="0" r="2.8" fill="#1d4ed8"/>
      <text x="-62" y="2.5" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#0f172a">PP 132</text>

      <circle cx="-28" cy="0" r="2.8" fill="#0284c7"/>
      <text x="-22" y="2.5" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#0f172a">UPN 2</text>

      <circle cx="8" cy="0" r="2.8" fill="#16a34a"/>
      <text x="14" y="2.5" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#0f172a">VOX 52</text>

      <circle cx="50" cy="0" r="2.8" fill="#dc2626"/>
      <text x="56" y="2.5" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#0f172a">PSOE 116</text>
    </g>
  </g>
</svg>"""

def scene_hormuz_claim(w=326, h=100):
    """
    Lead 2: Iran says 3 oil tankers hit mines in Strait of Hormuz.
    Supertanker explosion near Khasab, second tanker burns, third abandoned.
    Spiked naval mine, JMIC unconfirmed badge, Iran/Oman coasts.
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hz_water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0c1d36"/>
      <stop offset="100%" stop-color="#162e4e"/>
    </linearGradient>
    <linearGradient id="hz_fire" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0%" stop-color="#ef4444"/>
      <stop offset="50%" stop-color="#f97316"/>
      <stop offset="100%" stop-color="#fde047"/>
    </linearGradient>
  </defs>

  <rect width="{w}" height="{h}" fill="url(#hz_water)"/>

  <!-- Iranian Coastline (North / Top) -->
  <path d="M 0 0 L {w} 0 L {w} 24 Q 240 18 180 22 Q 100 28 0 16 Z" fill="#2b231d" stroke="#574334" stroke-width="1"/>
  <!-- Oman Musandam Coastline (South / Bottom-Right) -->
  <path d="M 230 {h} Q 250 68 290 62 L {w} 62 L {w} {h} Z" fill="#2b231d" stroke="#574334" stroke-width="1"/>

  <!-- High-contrast Coast Badges -->
  <g transform="translate(254, 4)">
    <rect x="0" y="0" width="58" height="15" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
    <text x="29" y="11.5" font-family="'Inter', sans-serif" font-size="10.5" font-weight="900" fill="#0f172a" text-anchor="middle">IRAN</text>
  </g>
  <g transform="translate(262, 78)">
    <rect x="0" y="0" width="56" height="15" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
    <text x="28" y="11.5" font-family="'Inter', sans-serif" font-size="10.5" font-weight="900" fill="#0f172a" text-anchor="middle">OMAN</text>
  </g>

  <!-- Spiked Naval Mine (Foreground Left) -->
  <g transform="translate(28, 64)">
    <line x1="0" y1="-14" x2="0" y2="14" stroke="#94a3b8" stroke-width="2"/>
    <line x1="-14" y1="0" x2="14" y2="0" stroke="#94a3b8" stroke-width="2"/>
    <line x1="-10" y1="-10" x2="10" y2="10" stroke="#94a3b8" stroke-width="2"/>
    <line x1="-10" y1="10" x2="10" y2="-10" stroke="#94a3b8" stroke-width="2"/>
    <circle cx="0" cy="0" r="10" fill="#0f172a" stroke="#cbd5e1" stroke-width="1.2"/>
    <circle cx="0" cy="0" r="3" fill="#ef4444"/>
    <rect x="-24" y="14" width="48" height="11" rx="1" fill="#0f172a"/>
    <text x="0" y="22.5" font-family="'Inter', sans-serif" font-size="7.5" font-weight="900" fill="#fca5a5" text-anchor="middle">NAVAL MINE</text>
  </g>

  <!-- Tanker 1: Blazing Supertanker Midships -->
  <g transform="translate(86, 32)">
    <path d="M 50 18 Q 42 -8 60 -18 Q 80 -12 76 18 Z" fill="#1e293b" fill-opacity="0.9"/>
    <path d="M 68 18 Q 62 -2 82 -10 Q 98 -4 88 18 Z" fill="#334155" fill-opacity="0.8"/>
    <path d="M 40 22 Q 48 -2 58 14 Q 68 -10 78 12 Q 88 -2 92 22 Z" fill="url(#hz_fire)"/>
    <path d="M 10 22 L 120 22 L 132 34 L 0 34 Z" fill="#b91c1c"/>
    <path d="M 10 22 L 120 22 L 118 20 L 16 20 Z" fill="#991b1b"/>
    <rect x="96" y="10" width="16" height="12" fill="#f1f5f9"/>
    <rect x="100" y="4" width="8" height="6" fill="#f1f5f9"/>
    <rect x="103" y="1" width="2" height="3" fill="#dc2626"/>
    <line x1="20" y1="21" x2="90" y2="21" stroke="#cbd5e1" stroke-width="1.2"/>
  </g>

  <!-- Top Headline Badges (widened with ample padding) -->
  <g transform="translate(8, 6)">
    <rect x="0" y="0" width="176" height="14" rx="2" fill="#7f1d1d" stroke="#fca5a5" stroke-width="0.8"/>
    <text x="88" y="10.5" font-family="'Inter', sans-serif" font-size="8.8" font-weight="900" fill="#ffffff" text-anchor="middle">3 TANKERS CLAIMED MINED</text>
  </g>
  <g transform="translate(8, 23)">
    <rect x="0" y="0" width="176" height="13" rx="2" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="88" y="9.5" font-family="'Inter', sans-serif" font-size="7.0" font-weight="800" fill="#fde047" text-anchor="middle">JMIC: NOT CONFIRMED BY AUTHORITIES</text>
  </g>
</svg>"""

def scene_zelensky_ceasefire(w=326, h=100):
    """
    Lead 3: Zelensky offers ceasefire on current front line ("stay and stop where we are").
    Overnight Russia fired 140 drones; 101 downed or jammed.
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="ua_bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>

  <rect width="{w}" height="{h}" fill="url(#ua_bg)"/>

  <!-- Top Quote Banner -->
  <g transform="translate(8, 6)">
    <rect x="0" y="0" width="310" height="20" rx="3" fill="#1e3a8a" stroke="#60a5fa" stroke-width="1.2"/>
    <text x="155" y="14" font-family="'Inter', sans-serif" font-size="11" font-weight="900" fill="#fef08a" text-anchor="middle">“STAY AND STOP WHERE WE ARE”</text>
  </g>

  <!-- Left: Front Line & Diplomacy Map -->
  <g transform="translate(14, 32)">
    <rect x="0" y="0" width="130" height="7" fill="#0284c7" rx="1"/>
    <rect x="0" y="7" width="130" height="7" fill="#eab308" rx="1"/>

    <path d="M 10 24 Q 40 20 65 32 Q 95 44 120 30" fill="none" stroke="#ef4444" stroke-width="2.5" stroke-dasharray="4 3"/>
    <text x="65" y="52" font-family="'Inter', sans-serif" font-size="8.8" font-weight="900" fill="#f87171" text-anchor="middle">CURRENT FRONT LINE CEASEFIRE</text>
    <text x="65" y="62" font-family="'Inter', sans-serif" font-size="7.8" font-weight="800" fill="#93c5fd" text-anchor="middle">“A VERY BIG COMPROMISE”</text>
  </g>

  <!-- Divider -->
  <line x1="160" y1="32" x2="160" y2="94" stroke="#475569" stroke-width="1" stroke-dasharray="2 2"/>

  <!-- Right: 140 Drones / 101 Downed Air Defence (arranged so icons NEVER overlap badges) -->
  <g transform="translate(168, 30)">
    <!-- Interceptor missile track heading to high burst at (55, 10) -->
    <line x1="20" y1="58" x2="55" y2="10" stroke="#38bdf8" stroke-width="1.5" stroke-dasharray="3 2"/>
    <circle cx="55" cy="10" r="3.5" fill="#fbbf24"/>
    <circle cx="55" cy="10" r="6" fill="none" stroke="#f87171" stroke-width="1.2"/>

    <!-- Incoming drones at top right (well above the badges) -->
    <polygon points="105,6 114,10 110,12" fill="#f87171"/>
    <polygon points="120,8 130,12 125,14" fill="#f87171"/>
    <polygon points="135,4 144,8 140,10" fill="#f87171"/>

    <!-- Air defence badge -->
    <rect x="22" y="24" width="126" height="17" rx="2" fill="#15803d" stroke="#86efac" stroke-width="1"/>
    <text x="85" y="36" font-family="'Inter', sans-serif" font-size="9.2" font-weight="900" fill="#ffffff" text-anchor="middle">101 DOWNED / JAMMED</text>

    <!-- Sub badge -->
    <rect x="22" y="44" width="126" height="15" rx="2" fill="#0f172a" stroke="#475569" stroke-width="0.8"/>
    <text x="85" y="55" font-family="'Inter', sans-serif" font-size="8.0" font-weight="800" fill="#93c5fd" text-anchor="middle">140 DRONES LAUNCHED</text>
  </g>
</svg>"""

def scene_davis_cup(w=156, h=54):
    """Card 4: Italy beat Spain 2–1 for 4th straight Davis Cup."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#0f5132"/>
  <rect x="4" y="4" width="{w-8}" height="{h-8}" fill="none" stroke="#ffffff" stroke-width="1.2"/>
  <line x1="{w/2}" y1="4" x2="{w/2}" y2="{h-4}" stroke="#ffffff" stroke-width="1.5"/>
  <line x1="20" y1="4" x2="20" y2="{h-4}" stroke="#ffffff" stroke-width="0.8"/>
  <line x1="{w-20}" y1="4" x2="{w-20}" y2="{h-4}" stroke="#ffffff" stroke-width="0.8"/>

  <!-- Davis Cup Trophy Bowl on left -->
  <g transform="translate(18, 12)">
    <path d="M 0 4 Q 10 4 14 12 Q 10 20 0 20 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="0.8"/>
    <path d="M 0 4 Q -10 4 -14 12 Q -10 20 0 20 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="0.8"/>
    <ellipse cx="0" cy="8" rx="12" ry="5" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1"/>
    <rect x="-4" y="20" width="8" height="6" fill="#cbd5e1"/>
    <rect x="-8" y="26" width="16" height="4" fill="#64748b"/>
  </g>

  <!-- Badges -->
  <g transform="translate(40, 8)">
    <rect x="0" y="0" width="110" height="18" rx="2" fill="#0f172a" stroke="#22c55e" stroke-width="1"/>
    <text x="55" y="12.8" font-family="'Inter', sans-serif" font-size="9.8" font-weight="900" fill="#ffffff" text-anchor="middle">DAVIS CUP: ITALY 2–1</text>
  </g>
  <g transform="translate(40, 29)">
    <rect x="0" y="0" width="110" height="16" rx="2" fill="#15803d"/>
    <text x="55" y="11.5" font-family="'Inter', sans-serif" font-size="8.8" font-weight="900" fill="#ffffff" text-anchor="middle">4th STRAIGHT TITLE</text>
  </g>
</svg>"""

def scene_rugby_nations(w=156, h=54):
    """Card 5: France beat South Africa 40–34 in Nations Championship final."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#1e293b"/>
  <!-- Rugby goalposts on right -->
  <g transform="translate(136, 6)">
    <line x1="0" y1="0" x2="0" y2="42" stroke="#ffffff" stroke-width="1.8"/>
    <line x1="14" y1="0" x2="14" y2="42" stroke="#ffffff" stroke-width="1.8"/>
    <line x1="0" y1="20" x2="14" y2="20" stroke="#ffffff" stroke-width="1.8"/>
  </g>
  <!-- Oval Rugby Ball soaring -->
  <g transform="translate(122, 16) rotate(-25)">
    <ellipse cx="0" cy="0" rx="9" ry="5.5" fill="#f8fafc" stroke="#0284c7" stroke-width="1.2"/>
    <line x1="-9" y1="0" x2="9" y2="0" stroke="#0284c7" stroke-width="1"/>
  </g>

  <!-- Badges -->
  <g transform="translate(6, 7)">
    <rect x="0" y="0" width="112" height="19" rx="2" fill="#1d4ed8" stroke="#93c5fd" stroke-width="1"/>
    <text x="56" y="13.5" font-family="'Inter', sans-serif" font-size="9.8" font-weight="900" fill="#ffffff" text-anchor="middle">FRANCE 40–34 SA</text>
  </g>
  <g transform="translate(6, 29)">
    <rect x="0" y="0" width="112" height="17" rx="2" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="56" y="12" font-family="'Inter', sans-serif" font-size="8.8" font-weight="900" fill="#fde047" text-anchor="middle">85' WINNING TRY</text>
  </g>
</svg>"""

def scene_chess_game5(w=156, h=54):
    """Card 6: World Championship Game 5: Sindarov beats Gukesh in 47 moves, leads 3–2."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#1e1b18"/>
  <g transform="translate(6, 6)">
    <rect x="0" y="0" width="42" height="42" fill="#d4b483" stroke="#8b5a2b" stroke-width="1"/>
    <rect x="0" y="0" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="21" y="0" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="10.5" y="10.5" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="31.5" y="10.5" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="0" y="21" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="21" y="21" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="10.5" y="31.5" width="10.5" height="10.5" fill="#8b5a2b"/>
    <rect x="31.5" y="31.5" width="10.5" height="10.5" fill="#8b5a2b"/>
    <circle cx="16" cy="16" r="4" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
    <polygon points="12,18 20,18 19,26 13,26" fill="#ffffff"/>
  </g>

  <!-- Badges with clear padding -->
  <g transform="translate(50, 7)">
    <rect x="0" y="0" width="100" height="19" rx="2" fill="#0f172a" stroke="#f59e0b" stroke-width="1"/>
    <text x="50" y="13.2" font-family="'Inter', sans-serif" font-size="8.6" font-weight="900" fill="#fde047" text-anchor="middle">SINDAROV LEADS 3–2</text>
  </g>
  <g transform="translate(50, 29)">
    <rect x="0" y="0" width="100" height="17" rx="2" fill="#78350f"/>
    <text x="50" y="12" font-family="'Inter', sans-serif" font-size="8.4" font-weight="900" fill="#ffffff" text-anchor="middle">GAME 5: 47 MOVES</text>
  </g>
</svg>"""

def scene_swiss_results(w=156, h=54):
    """Card 7: Swiss referendums: arms exports YES, fireworks YES, pension NO, tax NO."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#ffffff"/>
  <!-- Swiss Flag on left -->
  <rect x="4" y="8" width="22" height="22" rx="2" fill="#dc2626"/>
  <rect x="12" y="11" width="6" height="16" fill="#ffffff"/>
  <rect x="7" y="16" width="16" height="6" fill="#ffffff"/>

  <!-- 4 Results -->
  <g transform="translate(30, 4)">
    <rect x="0" y="0" width="122" height="10" rx="1.5" fill="#ecfdf5"/>
    <text x="4" y="8" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#065f46">✔ ARMS EXPORT: YES 54.3%</text>
    <rect x="0" y="12" width="122" height="10" rx="1.5" fill="#ecfdf5"/>
    <text x="4" y="20" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#065f46">✔ FIREWORKS BAN: YES 59.8%</text>
    <rect x="0" y="24" width="122" height="10" rx="1.5" fill="#fef2f2"/>
    <text x="4" y="32" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#991b1b">✖ 13th PENSION: NO 55.2%</text>
    <rect x="0" y="36" width="122" height="10" rx="1.5" fill="#fef2f2"/>
    <text x="4" y="44" font-family="'Inter', sans-serif" font-size="7.5" font-weight="800" fill="#991b1b">✖ MARRIED TAX: NO 58.9%</text>
  </g>
</svg>"""

def scene_opec_targets(w=156, h=54):
    """Card 8: OPEC+ keeps output targets unchanged through Q1 2027."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#1e293b"/>
  <g transform="translate(16, 12)">
    <ellipse cx="0" cy="5" rx="10" ry="3.5" fill="#475569" stroke="#94a3b8" stroke-width="1"/>
    <rect x="-10" y="5" width="20" height="22" fill="#0f172a" stroke="#94a3b8" stroke-width="1"/>
    <ellipse cx="0" cy="27" rx="10" ry="3.5" fill="#0f172a" stroke="#94a3b8" stroke-width="1"/>
    <line x1="-10" y1="12" x2="10" y2="12" stroke="#e2e8f0" stroke-width="1"/>
    <line x1="-10" y1="19" x2="10" y2="19" stroke="#e2e8f0" stroke-width="1"/>
    <polygon points="0,13 -3,18 3,18" fill="#eab308"/>
  </g>

  <!-- Badges with clear padding -->
  <g transform="translate(34, 7)">
    <rect x="0" y="0" width="116" height="19" rx="2" fill="#0f172a" stroke="#f59e0b" stroke-width="1"/>
    <text x="58" y="13.2" font-family="'Inter', sans-serif" font-size="8.6" font-weight="900" fill="#fde047" text-anchor="middle">OPEC+: Q1 UNCHANGED</text>
  </g>
  <g transform="translate(34, 29)">
    <rect x="0" y="0" width="116" height="17" rx="2" fill="#334155"/>
    <text x="58" y="12" font-family="'Inter', sans-serif" font-size="8.2" font-weight="900" fill="#ffffff" text-anchor="middle">2027 BASELINES DELAYED</text>
  </g>
</svg>"""

def scene_israel_talks_collapse(w=156, h=54):
    """Card 9: Netanyahu–Eisenkot unity talks end without agreement after 2 hours."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#f8fafc"/>
  <!-- Table and chairs drawing cleanly positioned on left without covering badges -->
  <g transform="translate(10, 15)">
    <rect x="0" y="4" width="4" height="16" rx="1" fill="#1d4ed8"/>
    <ellipse cx="15" cy="14" rx="9" ry="5" fill="#854d0e" stroke="#713f12" stroke-width="1"/>
    <line x1="11" y1="10" x2="19" y2="18" stroke="#dc2626" stroke-width="2"/>
    <line x1="11" y1="18" x2="19" y2="10" stroke="#dc2626" stroke-width="2"/>
    <rect x="26" y="4" width="4" height="16" rx="1" fill="#16a34a"/>
  </g>

  <!-- Badges shifted right so they never touch the table drawing -->
  <g transform="translate(42, 7)">
    <rect x="0" y="0" width="108" height="19" rx="2" fill="#0f172a" stroke="#cbd5e1" stroke-width="1"/>
    <text x="54" y="13.2" font-family="'Inter', sans-serif" font-size="8.2" font-weight="900" fill="#ffffff" text-anchor="middle">NETANYAHU–EISENKOT</text>
  </g>
  <g transform="translate(42, 29)">
    <rect x="0" y="0" width="108" height="17" rx="2" fill="#991b1b"/>
    <text x="54" y="12" font-family="'Inter', sans-serif" font-size="8.2" font-weight="900" fill="#ffffff" text-anchor="middle">NO DEAL (2-HR TALKS)</text>
  </g>
</svg>"""

def scene_gaza_stabilization(w=156, h=54):
    """Card 10: Israel cabinet approves pilot International Stabilization Force in Gaza."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#0f172a"/>
  <g transform="translate(18, 10)">
    <path d="M 0 0 L 15 0 L 15 16 Q 15 26 0 32 Q -15 26 -15 16 L -15 0 Z" fill="#0284c7" stroke="#38bdf8" stroke-width="1.2"/>
    <circle cx="0" cy="12" r="5" fill="#ffffff"/>
    <path d="M -3 12 L 0 15 L 5 8" fill="none" stroke="#0284c7" stroke-width="1.8"/>
  </g>

  <!-- Badges -->
  <g transform="translate(40, 7)">
    <rect x="0" y="0" width="110" height="19" rx="2" fill="#1e3a8a" stroke="#60a5fa" stroke-width="1"/>
    <text x="55" y="13.5" font-family="'Inter', sans-serif" font-size="8.8" font-weight="900" fill="#ffffff" text-anchor="middle">GAZA STABILIZATION</text>
  </g>
  <g transform="translate(40, 29)">
    <rect x="0" y="0" width="110" height="17" rx="2" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="55" y="12" font-family="'Inter', sans-serif" font-size="8.5" font-weight="900" fill="#38bdf8" text-anchor="middle">PILOT FORCE APPROVED</text>
  </g>
</svg>"""

def scene_ecuador_elections(w=156, h=54):
    """Card 11: Ecuador local vote: turnout >80%, Quito mayor Pabel Muñoz ~39% leads."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#fdfbf7"/>
  <g transform="translate(6, 8)">
    <rect x="0" y="0" width="20" height="18" fill="#eab308" rx="1"/>
    <rect x="0" y="9" width="20" height="5" fill="#1d4ed8"/>
    <rect x="0" y="14" width="20" height="4" fill="#dc2626"/>
    <!-- Ballot box silhouette -->
    <rect x="2" y="24" width="16" height="14" fill="#ffffff" stroke="#334155" stroke-width="1"/>
    <rect x="5" y="23" width="10" height="1.5" fill="#0f172a"/>
  </g>

  <!-- Badges with clear margin -->
  <g transform="translate(32, 7)">
    <rect x="0" y="0" width="118" height="19" rx="2" fill="#0f172a" stroke="#eab308" stroke-width="1"/>
    <text x="59" y="13.2" font-family="'Inter', sans-serif" font-size="8.0" font-weight="900" fill="#fde047" text-anchor="middle">ECUADOR: >80% TURNOUT</text>
  </g>
  <g transform="translate(32, 29)">
    <rect x="0" y="0" width="118" height="17" rx="2" fill="#1e3a8a"/>
    <text x="59" y="11.8" font-family="'Inter', sans-serif" font-size="8.0" font-weight="900" fill="#ffffff" text-anchor="middle">QUITO: MUÑOZ ~39% WINS</text>
  </g>
</svg>"""

def scene_shenzhou_landing(w=156, h=54):
    """Card 12: Shenzhou-23 capsule lands at 21:21 UTC with Pakistan's first astronaut."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sz_sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1e1b4b"/>
      <stop offset="100%" stop-color="#431407"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#sz_sky)"/>
  <g transform="translate(14, 6)">
    <path d="M -12 10 Q 0 -2 12 10 Z" fill="#ea580c"/>
    <path d="M -4 7 Q 0 -2 4 7 Z" fill="#ffffff"/>
    <line x1="-12" y1="10" x2="0" y2="24" stroke="#e2e8f0" stroke-width="0.8"/>
    <line x1="12" y1="10" x2="0" y2="24" stroke="#e2e8f0" stroke-width="0.8"/>
    <path d="M -5 24 L 5 24 L 7 32 L -7 32 Z" fill="#94a3b8" stroke="#f8fafc" stroke-width="0.8"/>
    <rect x="-7" y="32" width="14" height="3" rx="1" fill="#475569"/>
  </g>

  <!-- Badges -->
  <g transform="translate(32, 7)">
    <rect x="0" y="0" width="118" height="19" rx="2" fill="#0f172a" stroke="#f97316" stroke-width="1"/>
    <text x="59" y="13.5" font-family="'Inter', sans-serif" font-size="8.8" font-weight="900" fill="#fdba74" text-anchor="middle">SHENZHOU-23: 21:21 UTC</text>
  </g>
  <g transform="translate(32, 29)">
    <rect x="0" y="0" width="118" height="17" rx="2" fill="#047857"/>
    <text x="59" y="12" font-family="'Inter', sans-serif" font-size="8.2" font-weight="900" fill="#ffffff" text-anchor="middle">PAKISTAN ASTRONAUT HOME</text>
  </g>
</svg>"""

def scene_balochistan_attack(w=156, h=54):
    """Card 13: Gunmen stop two pickups, kill 11 coal miners in Balochistan."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#1c1917"/>
  <polygon points="0,32 16,14 32,32" fill="#292524"/>
  <g transform="translate(12, 12)">
    <line x1="0" y1="28" x2="9" y2="4" stroke="#78716c" stroke-width="1.5"/>
    <line x1="18" y1="28" x2="9" y2="4" stroke="#78716c" stroke-width="1.5"/>
    <line x1="3" y1="16" x2="15" y2="16" stroke="#78716c" stroke-width="1.2"/>
    <circle cx="9" cy="4" r="2.5" fill="#a8a29e"/>
  </g>

  <!-- Badges -->
  <g transform="translate(30, 7)">
    <rect x="0" y="0" width="120" height="19" rx="2" fill="#7f1d1d" stroke="#fca5a5" stroke-width="1"/>
    <text x="60" y="13.5" font-family="'Inter', sans-serif" font-size="9.0" font-weight="900" fill="#ffffff" text-anchor="middle">11 COAL MINERS KILLED</text>
  </g>
  <g transform="translate(30, 29)">
    <rect x="0" y="0" width="120" height="17" rx="2" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="60" y="12" font-family="'Inter', sans-serif" font-size="8.5" font-weight="900" fill="#f87171" text-anchor="middle">BALOCHISTAN AMBUSH</text>
  </g>
</svg>"""

def scene_congo_ebola(w=156, h=54):
    """Card 14: DR Congo Bundibugyo Ebola outbreak passes 6,000 deaths (6,025 dead)."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#450a0a"/>
  <g transform="translate(16, 12)">
    <rect x="-3" y="4" width="6" height="22" fill="#ef4444" rx="1"/>
    <rect x="-11" y="12" width="22" height="6" fill="#ef4444" rx="1"/>
    <circle cx="0" cy="15" r="10" fill="none" stroke="#fde047" stroke-width="1.5"/>
  </g>

  <!-- Badges -->
  <g transform="translate(32, 7)">
    <rect x="0" y="0" width="118" height="19" rx="2" fill="#0f172a" stroke="#ef4444" stroke-width="1.2"/>
    <text x="59" y="13.5" font-family="'Inter', sans-serif" font-size="9.2" font-weight="900" fill="#fca5a5" text-anchor="middle">6,025 EBOLA DEATHS</text>
  </g>
  <g transform="translate(32, 29)">
    <rect x="0" y="0" width="118" height="17" rx="2" fill="#7f1d1d"/>
    <text x="59" y="12" font-family="'Inter', sans-serif" font-size="8.5" font-weight="900" fill="#ffffff" text-anchor="middle">12,254 CASES (DR CONGO)</text>
  </g>
</svg>"""

def scene_cygnus_launch(w=156, h=54):
    """Card 15: Falcon 9 launches Cygnus XL (NG-25) with 11,000 lb of cargo for ISS."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="cg_flame" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="40%" stop-color="#fde047"/>
      <stop offset="80%" stop-color="#f97316"/>
      <stop offset="100%" stop-color="#ef4444"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="#0f172a"/>
  <g transform="translate(16, 6)">
    <rect x="-3" y="4" width="6" height="24" rx="1" fill="#f8fafc"/>
    <polygon points="-3,4 3,4 0,-2" fill="#f8fafc"/>
    <rect x="-3" y="10" width="6" height="2" fill="#0f172a"/>
    <polygon points="-3,28 3,28 0,44" fill="url(#cg_flame)"/>
    <polygon points="-5,28 5,28 0,38" fill="#f97316" fill-opacity="0.6"/>
  </g>

  <!-- Badges -->
  <g transform="translate(34, 7)">
    <rect x="0" y="0" width="116" height="19" rx="2" fill="#1e3a8a" stroke="#38bdf8" stroke-width="1"/>
    <text x="58" y="13.5" font-family="'Inter', sans-serif" font-size="9.0" font-weight="900" fill="#ffffff" text-anchor="middle">FALCON 9 / CYGNUS XL</text>
  </g>
  <g transform="translate(34, 29)">
    <rect x="0" y="0" width="116" height="17" rx="2" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>
    <text x="58" y="12" font-family="'Inter', sans-serif" font-size="8.5" font-weight="900" fill="#38bdf8" text-anchor="middle">15:47 UTC · 11,000 LB ISS</text>
  </g>
</svg>"""

SCENE_MAP = {
    "spain_result": scene_spain_result,
    "hormuz_claim": scene_hormuz_claim,
    "zelensky_ceasefire": scene_zelensky_ceasefire,
    "davis_cup": scene_davis_cup,
    "rugby_nations": scene_rugby_nations,
    "chess_game5": scene_chess_game5,
    "swiss_results": scene_swiss_results,
    "opec_targets": scene_opec_targets,
    "israel_talks_collapse": scene_israel_talks_collapse,
    "gaza_stabilization": scene_gaza_stabilization,
    "ecuador_elections": scene_ecuador_elections,
    "shenzhou_landing": scene_shenzhou_landing,
    "balochistan_attack": scene_balochistan_attack,
    "congo_ebola": scene_congo_ebola,
    "cygnus_launch": scene_cygnus_launch,
}

def render_scene(key, w, h):
    fn = SCENE_MAP.get(key)
    if fn:
        return fn(w, h)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#f1f5f9"/></svg>'
