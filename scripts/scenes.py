"""
scenes.py - Rich, recognizable vector SVG illustrations for Sunday 29 Nov 2026.
Every scene depicts the actual event with clean craft and legible labels (>= 8.5–10.5px bold).
Zero clipped text, zero overlapping labels, high contrast.
Leads h=100, 12 cards h=54 (giving clear, recognizable visual pictures of each event).
"""

def scene_spain_election(w=326, h=100):
    """
    Spain: Polling station with voting queue, ballot box with 29N ballot falling,
    Spanish flag colors, and 350-seat parliament hemicycle (176 needed for majority).
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sp_bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fdfbf7"/>
      <stop offset="100%" stop-color="#f3ede0"/>
    </linearGradient>
    <linearGradient id="sp_box" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#e2e8f0" stop-opacity="0.95"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#sp_bg)"/>

  <!-- Spanish flag banner stripe top-right -->
  <path d="M 220 0 L {w} 0 L {w} 16 L 208 16 Z" fill="#ad1519"/>
  <path d="M 208 4 L {w} 4 L {w} 12 L 204 12 Z" fill="#fabd00"/>

  <!-- Polling station interior wall & floor -->
  <line x1="0" y1="74" x2="{w}" y2="74" stroke="#cbd5e1" stroke-width="1.2"/>
  <rect x="0" y="74" width="{w}" height="26" fill="#ebe4d6"/>

  <!-- Voting Queue: citizen silhouettes -->
  <!-- Person 1 -->
  <circle cx="20" cy="50" r="5" fill="#334155"/>
  <path d="M 13 60 Q 20 55 27 60 L 25 74 L 15 74 Z" fill="#334155"/>
  <!-- Person 2 -->
  <circle cx="42" cy="48" r="5.5" fill="#475569"/>
  <path d="M 34 59 Q 42 54 50 59 L 48 74 L 36 74 Z" fill="#475569"/>
  <!-- Person 3 (voting booth partition) -->
  <rect x="60" y="32" width="18" height="42" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.2"/>
  <circle cx="69" cy="44" r="5" fill="#1e293b"/>
  <path d="M 62 55 Q 69 50 76 55 L 75 74 L 63 74 Z" fill="#1e293b"/>
  <!-- Voter dropping ballot -->
  <circle cx="102" cy="42" r="5.5" fill="#0f172a"/>
  <path d="M 94 53 Q 102 48 110 53 L 108 74 L 96 74 Z" fill="#0f172a"/>
  <path d="M 107 50 Q 118 47 128 47" stroke="#0f172a" stroke-width="3" stroke-linecap="round" fill="none"/>

  <!-- Table for Ballot Box -->
  <rect x="114" y="60" width="60" height="15" fill="#854d0e" rx="1"/>
  <rect x="118" y="75" width="7" height="22" fill="#713f12"/>
  <rect x="163" y="75" width="7" height="22" fill="#713f12"/>

  <!-- Transparent Perspex Ballot Box (Urna) -->
  <rect x="122" y="32" width="44" height="29" rx="2" fill="url(#sp_box)" stroke="#475569" stroke-width="1.5"/>
  <rect x="134" y="31" width="20" height="3" rx="1" fill="#0f172a"/>
  <rect x="128" y="50" width="14" height="7" rx="0.5" fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8" transform="rotate(-10 128 50)"/>
  <rect x="144" y="52" width="15" height="6" rx="0.5" fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8" transform="rotate(8 144 52)"/>
  
  <!-- Falling Ballot Paper with bold "29N" -->
  <g transform="translate(136, 17) rotate(-6)">
    <rect x="0" y="0" width="18" height="14" fill="#ffffff" stroke="#ad1519" stroke-width="1.5" rx="1"/>
    <text x="9" y="10.5" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#ad1519" text-anchor="middle">29N</text>
  </g>

  <!-- Parliament Hemicycle / Seat Arc (Right Side) -->
  <g transform="translate(254, 60)">
    <path d="M -54 0 A 54 54 0 0 1 -20 -50" fill="none" stroke="#0284c7" stroke-width="10"/>
    <path d="M -16 -51 A 54 54 0 0 1 20 -50" fill="none" stroke="#ef4444" stroke-width="10"/>
    <path d="M 24 -49 A 54 54 0 0 1 50 -20" fill="none" stroke="#65a30d" stroke-width="10"/>
    <path d="M 51 -16 A 54 54 0 0 1 54 0" fill="none" stroke="#94a3b8" stroke-width="10"/>
    <line x1="0" y1="0" x2="0" y2="-60" stroke="#b91c1c" stroke-width="2" stroke-dasharray="3 2"/>
    <text x="0" y="-10" font-family="'Inter', sans-serif" font-size="10" font-weight="900" fill="#0f172a" text-anchor="middle">176 OF 350</text>
    <text x="0" y="1" font-family="'Inter', sans-serif" font-size="9" font-weight="800" fill="#b91c1c" text-anchor="middle">MAJORITY</text>
    <g transform="translate(0, 15)">
      <circle cx="-34" cy="0" r="3" fill="#0284c7"/>
      <text x="-28" y="3" font-family="'Inter', sans-serif" font-size="8.5" font-weight="800" fill="#1e293b">PP</text>
      <circle cx="-6" cy="0" r="3" fill="#ef4444"/>
      <text x="0" y="3" font-family="'Inter', sans-serif" font-size="8.5" font-weight="800" fill="#1e293b">PSOE</text>
      <circle cx="22" cy="0" r="3" fill="#65a30d"/>
      <text x="28" y="3" font-family="'Inter', sans-serif" font-size="8.5" font-weight="800" fill="#1e293b">VOX</text>
    </g>
  </g>
</svg>"""

def scene_taiwan_nuclear(w=326, h=100):
    """
    Taiwan: Cooling towers with rising steam, reactor containment dome, power lines,
    atom symbol, and large green YES check badge with 61.99% YES.
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="tw_sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e0f2fe"/>
      <stop offset="100%" stop-color="#bae6fd"/>
    </linearGradient>
    <linearGradient id="tw_tower" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#94a3b8"/>
      <stop offset="40%" stop-color="#cbd5e1"/>
      <stop offset="100%" stop-color="#64748b"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#tw_sky)"/>

  <!-- Rolling hills behind plant -->
  <path d="M 0 72 Q 40 50 90 66 Q 150 46 210 72 L 210 100 L 0 100 Z" fill="#93c5fd" opacity="0.5"/>
  <rect x="0" y="76" width="{w}" height="24" fill="#475569"/>

  <!-- Steam clouds from cooling tower -->
  <ellipse cx="68" cy="22" rx="17" ry="12" fill="#ffffff" opacity="0.85"/>
  <ellipse cx="84" cy="14" rx="21" ry="13" fill="#ffffff" opacity="0.8"/>
  <ellipse cx="102" cy="10" rx="25" ry="12" fill="#ffffff" opacity="0.7"/>

  <!-- Hyperbolic Cooling Tower -->
  <path d="M 46 76 Q 58 44 61 30 L 79 30 Q 82 44 94 76 Z" fill="url(#tw_tower)"/>
  <ellipse cx="70" cy="30" rx="9" ry="2" fill="#475569"/>

  <!-- Containment Dome (Reactor building) -->
  <path d="M 102 76 L 102 52 Q 124 30 146 52 L 146 76 Z" fill="#64748b"/>
  <rect x="108" y="56" width="8" height="11" fill="#334155"/>

  <!-- Turbine hall -->
  <rect x="146" y="55" width="40" height="21" fill="#475569"/>

  <!-- High-voltage transmission pylon -->
  <g transform="translate(194, 25)">
    <line x1="14" y1="0" x2="5" y2="60" stroke="#334155" stroke-width="1.5"/>
    <line x1="14" y1="0" x2="23" y2="60" stroke="#334155" stroke-width="1.5"/>
    <line x1="0" y1="20" x2="28" y2="20" stroke="#334155" stroke-width="1.5"/>
    <line x1="2" y1="38" x2="26" y2="38" stroke="#334155" stroke-width="1.5"/>
    <line x1="0" y1="20" x2="132" y2="14" stroke="#0284c7" stroke-width="0.8"/>
    <line x1="28" y1="20" x2="132" y2="22" stroke="#0284c7" stroke-width="0.8"/>
  </g>

  <!-- Big Green YES Checkmark & Referendum Results Seal (Right Side) -->
  <g transform="translate(266, 48)">
    <circle cx="0" cy="0" r="40" fill="#dcfce7" stroke="#86efac" stroke-width="2.5"/>
    <circle cx="0" cy="0" r="34" fill="#15803d"/>
    <path d="M -22 -2 L -9 11 L 22 -19" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="-46" y="15" width="92" height="23" rx="3" fill="#0f172a"/>
    <text x="0" y="31" font-family="'Inter', sans-serif" font-size="12" font-weight="900" fill="#4ade80" text-anchor="middle">61.99% YES</text>
  </g>
  <!-- Atom symbol watermark -->
  <g transform="translate(26, 26)" opacity="0.35">
    <ellipse cx="0" cy="0" rx="16" ry="6" fill="none" stroke="#0284c7" stroke-width="1.2" transform="rotate(30)"/>
    <ellipse cx="0" cy="0" rx="16" ry="6" fill="none" stroke="#0284c7" stroke-width="1.2" transform="rotate(90)"/>
    <ellipse cx="0" cy="0" rx="16" ry="6" fill="none" stroke="#0284c7" stroke-width="1.2" transform="rotate(150)"/>
    <circle cx="0" cy="0" r="3" fill="#0284c7"/>
  </g>
</svg>"""

def scene_hormuz_tanker(w=326, h=100):
    """
    Hormuz: Large oil supertanker on fire with billowing smoke in Strait of Hormuz,
    floating spiked naval mine in foreground water, rugged coastlines.
    Labels drawn LAST in SVG so they sit in front of smoke:
    white/navy badges labeled IRAN and OMAN (10.5px bold).
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hz_sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090d16"/>
      <stop offset="50%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#451a03"/>
    </linearGradient>
    <linearGradient id="hz_sea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#0b1120"/>
    </linearGradient>
    <linearGradient id="hz_fire" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="35%" stop-color="#ea580c"/>
      <stop offset="80%" stop-color="#dc2626"/>
      <stop offset="100%" stop-color="#991b1b"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#hz_sky)"/>

  <!-- North coastline: IRAN (Rugged mountain silhouette) -->
  <path d="M 0 36 L 50 20 L 110 32 L 180 16 L 250 28 L {w} 18 L {w} 44 L 0 44 Z" fill="#1e293b"/>

  <!-- Sea water in strait -->
  <rect x="0" y="44" width="{w}" height="56" fill="url(#hz_sea)"/>
  <!-- Fire reflections on dark water -->
  <ellipse cx="155" cy="66" rx="55" ry="5" fill="#f97316" opacity="0.6"/>
  <ellipse cx="150" cy="74" rx="35" ry="3" fill="#ef4444" opacity="0.5"/>

  <!-- South coastline: OMAN (Musandam Peninsula at bottom right) -->
  <path d="M 235 100 L 255 78 L 288 84 L {w} 68 L {w} 100 Z" fill="#1e293b"/>

  <!-- Large Crude Oil Supertanker (VLCC) Hull -->
  <path d="M 70 56 L 95 68 L 225 68 L 244 56 L 238 50 L 76 50 Z" fill="#0f172a" stroke="#475569" stroke-width="1.2"/>
  <path d="M 78 60 L 95 68 L 225 68 L 238 60 Z" fill="#b91c1c"/>
  <line x1="85" y1="50" x2="200" y2="50" stroke="#cbd5e1" stroke-width="1.8"/>
  <line x1="95" y1="48" x2="190" y2="48" stroke="#94a3b8" stroke-width="1"/>
  <line x1="105" y1="50" x2="105" y2="47" stroke="#cbd5e1" stroke-width="1.5"/>
  <line x1="125" y1="50" x2="125" y2="47" stroke="#cbd5e1" stroke-width="1.5"/>
  <line x1="145" y1="50" x2="145" y2="47" stroke="#cbd5e1" stroke-width="1.5"/>
  <line x1="165" y1="50" x2="165" y2="47" stroke="#cbd5e1" stroke-width="1.5"/>

  <!-- Bridge Superstructure (Aft / Stern at right) -->
  <rect x="210" y="34" width="24" height="17" fill="#e2e8f0" stroke="#64748b" stroke-width="1"/>
  <rect x="214" y="29" width="16" height="5" fill="#cbd5e1"/>
  <rect x="212" y="36" width="20" height="3" fill="#0284c7"/>
  <rect x="222" y="24" width="6" height="6" fill="#dc2626"/>
  <line x1="225" y1="24" x2="225" y2="14" stroke="#ffffff" stroke-width="1.2"/>
  <line x1="220" y1="18" x2="230" y2="18" stroke="#ffffff" stroke-width="1.2"/>

  <!-- Heavy dark smoke clouds spreading into sky -->
  <ellipse cx="130" cy="22" rx="28" ry="16" fill="#1e293b" opacity="0.95"/>
  <ellipse cx="158" cy="15" rx="34" ry="18" fill="#0f172a" opacity="0.95"/>
  <ellipse cx="188" cy="10" rx="38" ry="16" fill="#18181b" opacity="0.9"/>

  <!-- Violent Fire and Flames erupting midships -->
  <path d="M 120 50 Q 128 26 138 22 Q 144 34 152 20 Q 160 32 170 24 Q 176 38 182 50 Z" fill="url(#hz_fire)"/>
  <path d="M 132 50 Q 140 32 148 26 Q 155 37 162 30 Q 168 42 174 50 Z" fill="#fbbf24"/>
  <path d="M 142 50 Q 148 38 154 34 Q 160 44 165 50 Z" fill="#ffffff"/>

  <!-- Spiked Naval Mine in Foreground (Left) -->
  <g transform="translate(42, 72)">
    <ellipse cx="0" cy="11" rx="18" ry="4" fill="none" stroke="#60a5fa" stroke-width="1.2" opacity="0.75"/>
    <circle cx="0" cy="0" r="13" fill="#18181b" stroke="#52525b" stroke-width="1.5"/>
    <line x1="0" y1="-13" x2="0" y2="-21" stroke="#27272a" stroke-width="3" stroke-linecap="round"/>
    <line x1="-10" y1="-8" x2="-17" y2="-15" stroke="#27272a" stroke-width="3" stroke-linecap="round"/>
    <line x1="10" y1="-8" x2="17" y2="-15" stroke="#27272a" stroke-width="3" stroke-linecap="round"/>
    <line x1="-13" y1="0" x2="-21" y2="0" stroke="#27272a" stroke-width="3" stroke-linecap="round"/>
    <line x1="13" y1="0" x2="21" y2="0" stroke="#27272a" stroke-width="3" stroke-linecap="round"/>
    <circle cx="0" cy="-3" r="3" fill="#ef4444"/>
    <text x="0" y="23" font-family="'Inter', sans-serif" font-size="9" font-weight="900" fill="#fca5a5" text-anchor="middle">NAVAL MINE</text>
  </g>

  <!-- LABELS (DRAWN LAST SO THEY SIT IN FRONT OF SMOKE) -->
  <rect x="6" y="5" width="124" height="17" rx="2" fill="#0f172a" opacity="0.95"/>
  <text x="68" y="17.5" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#f59e0b" text-anchor="middle">STRAIT OF HORMUZ</text>

  <rect x="180" y="4" width="52" height="17" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
  <text x="206" y="16.5" font-family="'Inter', sans-serif" font-size="10.5" font-weight="900" fill="#0f172a" text-anchor="middle">IRAN</text>

  <rect x="266" y="78" width="54" height="17" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
  <text x="293" y="90.5" font-family="'Inter', sans-serif" font-size="10.5" font-weight="900" fill="#0f172a" text-anchor="middle">OMAN</text>
</svg>"""

# 12 SMALLER DRAWN CARDS (w=156, h=54 - target 50-58px height)

def scene_taiwan_local(w=156, h=54):
    """Card 4: Taiwan island map, KMT holds Taipei 53.7%, DPP 10 of 22. Fits completely inside with 10px margin."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#f8fafc"/>
  <!-- Taiwan Island Silhouette -->
  <path d="M 22 4 Q 29 15 31 28 Q 28 42 18 50 Q 14 42 16 30 Q 18 15 22 4 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1"/>
  <!-- Taipei marked Blue (KMT) -->
  <circle cx="26" cy="11" r="4.5" fill="#0284c7"/>
  <!-- South/Central counties Green (DPP) -->
  <circle cx="24" cy="26" r="3.5" fill="#16a34a"/>
  <circle cx="19" cy="38" r="3.5" fill="#16a34a"/>
  
  <!-- Right side tally breakdown (ends at x=145, 11px margin from right edge 156) -->
  <rect x="42" y="5" width="103" height="18" rx="2" fill="#0f172a"/>
  <text x="93.5" y="18" font-family="'Inter', sans-serif" font-size="9" font-weight="900" fill="#38bdf8" text-anchor="middle">TAIPEI: CHIANG 53.7%</text>
  
  <!-- Bar breakdown of 22 posts: DPP 10, KMT 11 (fully inside x=42..145) -->
  <g transform="translate(42, 28)">
    <rect x="0" y="0" width="50" height="20" fill="#16a34a" rx="2"/>
    <text x="25" y="14" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#ffffff" text-anchor="middle">DPP 10</text>
    <rect x="53" y="0" width="50" height="20" fill="#0284c7" rx="2"/>
    <text x="78" y="14" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#ffffff" text-anchor="middle">KMT 11</text>
  </g>
</svg>"""

def scene_herzliya_talks(w=156, h=54):
    """
    Card 5: Herzliya talks, Netanyahu offers Eisenkot first turn as PM.
    Clean non-colliding layout:
    - Top banner: 'ROTATING PM OFFER'
    - Middle: Netanyahu (blue) left, conference table center, Eisenkot (green) right
    - Bottom: bold labels 'NETANYAHU' and 'EISENKOT (1st)' completely padded and separated.
    """
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#fdfbf7"/>
  
  <!-- Top Banner: ROTATING PM OFFER -->
  <rect x="22" y="3" width="112" height="15" rx="2" fill="#fef3c7" stroke="#d97706" stroke-width="0.8"/>
  <text x="78" y="14" font-family="'Inter', sans-serif" font-size="9" font-weight="900" fill="#92400e" text-anchor="middle">ROTATING PM OFFER</text>

  <!-- Negotiation Table in center -->
  <ellipse cx="78" cy="30" rx="22" ry="7" fill="#78350f" stroke="#451a03" stroke-width="1"/>
  <ellipse cx="78" cy="29" rx="19" ry="5.5" fill="#b45309"/>
  <!-- Circular rotation arrows on table -->
  <g transform="translate(78, 29)">
    <circle cx="0" cy="0" r="5" fill="#ffffff" stroke="#d97706" stroke-width="0.8"/>
    <path d="M -3 -1.5 A 3 3 0 0 1 3 -1.5" fill="none" stroke="#b45309" stroke-width="1.2"/>
    <path d="M 3 1.5 A 3 3 0 0 1 -3 1.5" fill="none" stroke="#b45309" stroke-width="1.2"/>
  </g>

  <!-- Left Side: Netanyahu seat & silhouette -->
  <rect x="24" y="22" width="15" height="13" rx="2" fill="#1e3a8a"/>
  <circle cx="31.5" cy="18" r="4" fill="#3b82f6"/>
  <text x="31.5" y="48" font-family="'Inter', sans-serif" font-size="8.8" font-weight="800" fill="#1e3a8a" text-anchor="middle">NETANYAHU</text>

  <!-- Right Side: Eisenkot seat & silhouette -->
  <rect x="117" y="22" width="15" height="13" rx="2" fill="#065f46"/>
  <circle cx="124.5" cy="18" r="4" fill="#10b981"/>
  <text x="124.5" y="48" font-family="'Inter', sans-serif" font-size="8.5" font-weight="800" fill="#065f46" text-anchor="middle">EISENKOT (1st)</text>
</svg>"""

def scene_ukraine_drones(w=156, h=54):
    """Card 6: Ukraine swarm of 162 drones at night over Kyiv city."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="uk_sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#020617"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#uk_sky)"/>
  <path d="M 0 54 L 20 42 L 35 48 L 45 36 L 50 36 L 55 48 L 80 44 L 95 38 L 105 46 L 125 36 L 135 42 L {w} 38 L {w} 54 Z" fill="#000000"/>
  <ellipse cx="48" cy="36" rx="5" ry="5" fill="#eab308"/>

  <polygon points="20,54 60,0 72,0" fill="#ffffff" opacity="0.12"/>
  <polygon points="120,54 80,0 90,0" fill="#ffffff" opacity="0.12"/>

  <g transform="translate(30, 12)">
    <polygon points="0,0 -6,-7 6,-7" fill="#cbd5e1"/>
    <circle cx="0" cy="1" r="1.5" fill="#ef4444"/>
  </g>
  <g transform="translate(74, 8)">
    <polygon points="0,0 -7,-8 7,-8" fill="#f8fafc"/>
    <circle cx="0" cy="1" r="1.5" fill="#ef4444"/>
  </g>
  <g transform="translate(114, 14)">
    <polygon points="0,0 -6,-7 6,-7" fill="#cbd5e1"/>
    <circle cx="0" cy="1" r="1.5" fill="#ef4444"/>
  </g>

  <line x1="20" y1="48" x2="60" y2="15" stroke="#ef4444" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="120" y1="46" x2="74" y2="10" stroke="#f97316" stroke-width="1.2" stroke-dasharray="3 3"/>

  <rect x="4" y="4" width="76" height="17" rx="2" fill="#b91c1c"/>
  <text x="42" y="16.5" font-family="'Inter', sans-serif" font-size="10" font-weight="900" fill="#ffffff" text-anchor="middle">162 DRONES</text>
</svg>"""

def scene_myanmar_air(w=156, h=54):
    """Card 7: Myanmar junta jets striking wedding venue. 60+ KILLED label fully inside."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="mm_sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#451a03"/>
      <stop offset="50%" stop-color="#9a3412"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#mm_sky)"/>

  <g transform="translate(38, 10) rotate(15)">
    <polygon points="0,0 -14,-5 -12,0 -14,5" fill="#1e293b"/>
    <polygon points="-5,-3 -12,-10 -11,-3" fill="#334155"/>
    <polygon points="-5,3 -12,10 -11,3" fill="#334155"/>
  </g>
  <g transform="translate(76, 16) rotate(15)">
    <polygon points="0,0 -12,-4 -10,0 -12,4" fill="#1e293b"/>
    <polygon points="-4,-2 -10,-8 -9,-2" fill="#334155"/>
    <polygon points="-4,2 -10,8 -9,2" fill="#334155"/>
  </g>

  <rect x="0" y="46" width="{w}" height="8" fill="#1c1917"/>
  <polygon points="108,46 122,32 138,46" fill="#f8fafc" stroke="#dc2626" stroke-width="1.2"/>

  <circle cx="116" cy="30" r="16" fill="#ef4444" opacity="0.85"/>
  <circle cx="116" cy="30" r="8" fill="#fde047"/>

  <!-- Badge 60+ KILLED (>= 10px, fully padded away from edges) -->
  <rect x="6" y="24" width="70" height="20" rx="2" fill="#000000" opacity="0.95"/>
  <text x="41" y="38" font-family="'Inter', sans-serif" font-size="10.5" font-weight="900" fill="#f87171" text-anchor="middle">60+ KILLED</text>
</svg>"""

def scene_saudi_intercept(w=156, h=54):
    """Card 8: Yemen/Saudi missile intercept. SAADA LAUNCHER HIT label fully inside."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#0f172a"/>
  <rect x="0" y="46" width="{w}" height="8" fill="#1e293b"/>
  <rect x="10" y="36" width="18" height="10" rx="2" fill="#334155"/>
  <rect x="32" y="30" width="20" height="16" rx="2" fill="#475569"/>
  <line x1="56" y1="46" x2="56" y2="24" stroke="#64748b" stroke-width="1.5"/>
  <circle cx="56" cy="22" r="3.5" fill="#f97316"/>

  <path d="M 0 40 Q 45 6 88 18" fill="none" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="3 1.5"/>
  <circle cx="88" cy="18" r="9" fill="#f59e0b"/>
  <circle cx="88" cy="18" r="4.5" fill="#ffffff"/>
  <path d="M 124 46 Q 108 32 88 18" fill="none" stroke="#38bdf8" stroke-width="1.8"/>

  <rect x="36" y="28" width="114" height="20" rx="2" fill="#1e293b" stroke="#38bdf8" stroke-width="1.2"/>
  <text x="93" y="42" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#38bdf8" text-anchor="middle">SAADA LAUNCHER HIT</text>
</svg>"""

def scene_berdiansk_strike(w=156, h=54):
    """Card 9: Berdiansk strike on Russian Rubikon elite drone unit base."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#18181b"/>
  <polygon points="12,48 12,30 55,16 85,30 85,48" fill="#3f3f46"/>
  <rect x="20" y="32" width="14" height="16" fill="#18181b"/>
  <line x1="38" y1="22" x2="34" y2="10" stroke="#71717a" stroke-width="1.5"/>

  <circle cx="62" cy="24" r="16" fill="#f97316" opacity="0.85"/>
  <circle cx="62" cy="24" r="9" fill="#fde047"/>

  <rect x="84" y="6" width="68" height="42" rx="2" fill="#09090b" stroke="#ef4444" stroke-width="1.2"/>
  <text x="118" y="22" font-family="'Inter', sans-serif" font-size="9" font-weight="800" fill="#f87171" text-anchor="middle">RUBIKON BASE</text>
  <text x="118" y="39" font-family="'Inter', sans-serif" font-size="12" font-weight="900" fill="#ffffff" text-anchor="middle">30+ DEAD</text>
</svg>"""

def scene_la_quake(w=156, h=54):
    """Card 10: Los Angeles M5.0 earthquake off Manhattan Beach pier with seismogram trace."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="la_grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fdba74"/>
      <stop offset="60%" stop-color="#fed7aa"/>
      <stop offset="100%" stop-color="#0284c7"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#la_grad)"/>
  <line x1="0" y1="36" x2="55" y2="36" stroke="#1e293b" stroke-width="2.5"/>
  <rect x="48" y="27" width="12" height="9" rx="1" fill="#0f172a"/>
  <line x1="15" y1="36" x2="15" y2="54" stroke="#1e293b" stroke-width="1.2"/>
  <line x1="30" y1="36" x2="30" y2="54" stroke="#1e293b" stroke-width="1.2"/>
  <line x1="45" y1="36" x2="45" y2="54" stroke="#1e293b" stroke-width="1.2"/>

  <path d="M 0 22 L 35 22 L 38 12 L 42 28 L 46 8 L 50 36 L 54 2 L 58 40 L 62 6 L 66 30 L 70 16 L 74 24 L 78 20 L {w} 22" fill="none" stroke="#dc2626" stroke-width="2.4" stroke-linejoin="round"/>

  <rect x="84" y="6" width="68" height="42" rx="2" fill="#0f172a"/>
  <text x="118" y="25" font-family="'Inter', sans-serif" font-size="15" font-weight="900" fill="#f87171" text-anchor="middle">M 5.0</text>
  <text x="118" y="39" font-family="'Inter', sans-serif" font-size="9" font-weight="800" fill="#cbd5e1" text-anchor="middle">OFF LA COAST</text>
</svg>"""

def scene_victoria_election(w=156, h=54):
    """Card 11: Victoria election, Parliament house, Carroll concedes to Jess Wilson."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#f8fafc"/>
  <rect x="8" y="24" width="62" height="24" fill="#cbd5e1" stroke="#64748b" stroke-width="1"/>
  <line x1="14" y1="24" x2="14" y2="48" stroke="#475569" stroke-width="2"/>
  <line x1="24" y1="24" x2="24" y2="48" stroke="#475569" stroke-width="2"/>
  <line x1="34" y1="24" x2="34" y2="48" stroke="#475569" stroke-width="2"/>
  <line x1="44" y1="24" x2="44" y2="48" stroke="#475569" stroke-width="2"/>
  <line x1="54" y1="24" x2="54" y2="48" stroke="#475569" stroke-width="2"/>
  <line x1="64" y1="24" x2="64" y2="48" stroke="#475569" stroke-width="2"/>
  <polygon points="5,24 39,10 73,24" fill="#94a3b8"/>

  <g transform="translate(74, 6)">
    <rect x="0" y="0" width="78" height="42" rx="2" fill="#0284c7"/>
    <text x="39" y="18" font-family="'Inter', sans-serif" font-size="10" font-weight="900" fill="#ffffff" text-anchor="middle">JESS WILSON</text>
    <text x="39" y="33" font-family="'Inter', sans-serif" font-size="9.2" font-weight="800" fill="#bae6fd" text-anchor="middle">COALITION WIN</text>
  </g>
</svg>"""

def scene_uganda_ebola(w=156, h=54):
    """Card 12: Uganda mRNA Ebola trial, vaccine vial and syringe. Clean bold labels."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#f1f5f9"/>
  <!-- Vaccine Vial (Clean, bold cross) -->
  <g transform="translate(12, 6)">
    <rect x="6" y="0" width="14" height="5" fill="#0284c7" rx="1"/>
    <rect x="8" y="5" width="10" height="3" fill="#cbd5e1"/>
    <rect x="2" y="8" width="22" height="34" rx="2" fill="#e2e8f0" stroke="#64748b" stroke-width="1.2"/>
    <rect x="3" y="18" width="20" height="23" rx="1" fill="#38bdf8" opacity="0.6"/>
    <!-- Red medical cross on vial -->
    <rect x="9" y="22" width="8" height="3" fill="#dc2626"/>
    <rect x="11.5" y="19.5" width="3" height="8" fill="#dc2626"/>
  </g>

  <!-- Syringe -->
  <g transform="translate(42, 11) rotate(35)">
    <line x1="0" y1="0" x2="16" y2="0" stroke="#64748b" stroke-width="1.2"/>
    <rect x="16" y="-4" width="26" height="8" rx="1" fill="#ffffff" stroke="#475569" stroke-width="1"/>
    <rect x="16" y="-3" width="18" height="6" fill="#38bdf8" opacity="0.7"/>
    <line x1="34" y1="0" x2="46" y2="0" stroke="#0f172a" stroke-width="2"/>
    <rect x="46" y="-5" width="2.5" height="10" fill="#0f172a"/>
  </g>

  <!-- High-contrast information box -->
  <g transform="translate(70, 6)">
    <rect x="0" y="0" width="82" height="42" rx="2" fill="#0f172a"/>
    <text x="41" y="18" font-family="'Inter', sans-serif" font-size="9.5" font-weight="800" fill="#38bdf8" text-anchor="middle">1st mRNA TRIAL</text>
    <text x="41" y="34" font-family="'Inter', sans-serif" font-size="10" font-weight="900" fill="#4ade80" text-anchor="middle">224 ENROLLED</text>
  </g>
</svg>"""

def scene_opec_meeting(w=156, h=54):
    """Card 13: OPEC+ meeting, oil barrels and flat output target trendline."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#f8fafc"/>
  <!-- Oil barrel silhouette -->
  <g transform="translate(8, 8)">
    <ellipse cx="14" cy="5" rx="12" ry="4" fill="#334155"/>
    <path d="M 2 5 L 2 32 A 12 4 0 0 0 26 32 L 26 5 Z" fill="#0f172a"/>
    <line x1="2" y1="14" x2="26" y2="14" stroke="#64748b" stroke-width="1"/>
    <line x1="2" y1="23" x2="26" y2="23" stroke="#64748b" stroke-width="1"/>
  </g>

  <!-- Clear decision box -->
  <g transform="translate(38, 6)">
    <rect x="0" y="0" width="114" height="42" rx="2" fill="#0f172a"/>
    <line x1="10" y1="21" x2="104" y2="21" stroke="#f59e0b" stroke-width="2.5"/>
    <circle cx="14" cy="21" r="3.5" fill="#f59e0b"/>
    <circle cx="100" cy="21" r="3.5" fill="#f59e0b"/>
    <text x="57" y="15" font-family="'Inter', sans-serif" font-size="9.5" font-weight="900" fill="#fbbf24" text-anchor="middle">Q1 2027 TARGETS</text>
    <text x="57" y="34" font-family="'Inter', sans-serif" font-size="9.2" font-weight="800" fill="#ffffff" text-anchor="middle">HELD UNCHANGED</text>
  </g>
</svg>"""

def scene_swiss_vote(w=156, h=54):
    """Card 14: Switzerland referendum ballot, Swiss cross, 4 national votes."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#fdfbf7"/>
  <g transform="translate(6, 8)">
    <rect x="0" y="0" width="28" height="38" rx="3" fill="#dc2626"/>
    <rect x="10" y="8" width="8" height="22" fill="#ffffff"/>
    <rect x="3" y="15" width="22" height="8" fill="#ffffff"/>
  </g>

  <g transform="translate(38, 6)">
    <rect x="0" y="0" width="114" height="42" rx="2" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
    <rect x="5" y="6" width="10" height="10" stroke="#16a34a" stroke-width="1.5" fill="#dcfce7"/>
    <path d="M 7 11 L 9 14 L 14 7" stroke="#16a34a" stroke-width="1.8" fill="none"/>
    <text x="19" y="14.5" font-family="'Inter', sans-serif" font-size="9.2" font-weight="800" fill="#15803d">+0.4% VAT PENSION</text>
    
    <rect x="5" y="23" width="10" height="10" stroke="#94a3b8" stroke-width="1.2" fill="#f8fafc"/>
    <text x="19" y="31.5" font-family="'Inter', sans-serif" font-size="9.2" font-weight="800" fill="#334155">FIREWORKS BAN</text>
  </g>
</svg>"""

def scene_davis_cup(w=156, h=54):
    """Card 15: Davis Cup final in Bologna, Spain v Italy, tennis court."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w}" height="{h}" fill="#15803d"/>
  <rect x="6" y="4" width="144" height="46" fill="#166534" stroke="#ffffff" stroke-width="1.2"/>
  <line x1="78" y1="4" x2="78" y2="50" stroke="#ffffff" stroke-width="1.5"/>
  <line x1="36" y1="12" x2="120" y2="12" stroke="#ffffff" stroke-width="0.8"/>
  <line x1="36" y1="42" x2="120" y2="42" stroke="#ffffff" stroke-width="0.8"/>
  <line x1="36" y1="12" x2="36" y2="42" stroke="#ffffff" stroke-width="0.8"/>
  <line x1="120" y1="12" x2="120" y2="42" stroke="#ffffff" stroke-width="0.8"/>
  <line x1="36" y1="27" x2="120" y2="27" stroke="#ffffff" stroke-width="0.8"/>

  <rect x="14" y="9" width="128" height="36" rx="2" fill="#0f172a" opacity="0.95"/>
  <text x="78" y="23" font-family="'Inter', sans-serif" font-size="9.8" font-weight="900" fill="#facc15" text-anchor="middle">DAVIS CUP FINAL</text>
  <text x="78" y="37" font-family="'Inter', sans-serif" font-size="10.8" font-weight="900" fill="#ffffff" text-anchor="middle">SPAIN vs ITALY</text>
</svg>"""

SCENE_FUNCTIONS = {
    "spain_election": scene_spain_election,
    "taiwan_nuclear": scene_taiwan_nuclear,
    "hormuz_tanker": scene_hormuz_tanker,
    "taiwan_local": scene_taiwan_local,
    "herzliya_talks": scene_herzliya_talks,
    "ukraine_drones": scene_ukraine_drones,
    "myanmar_air": scene_myanmar_air,
    "saudi_intercept": scene_saudi_intercept,
    "berdiansk_strike": scene_berdiansk_strike,
    "la_quake": scene_la_quake,
    "victoria_election": scene_victoria_election,
    "uganda_ebola": scene_uganda_ebola,
    "opec_meeting": scene_opec_meeting,
    "swiss_vote": scene_swiss_vote,
    "davis_cup": scene_davis_cup,
}

def render_scene(key, w, h):
    fn = SCENE_FUNCTIONS.get(key)
    if fn:
        return fn(w, h)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#eee"/></svg>'
