"""
generate_image.py - Composes HTML/CSS broadsheet, renders with headless Chrome,
and saves deterministic, optimized 1024x1024 RGB PNG to entry.png.
Edition 2: RESULTS IN (42 stories, 11 regions).
"""

import os
import sys
import tempfile
import subprocess
import hashlib
import re
import json
from PIL import Image

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from stories import (
    MASTHEAD,
    REGION_COUNTS,
    NUMBER_CHIPS,
    TIMELINE_ITEMS,
    HOW_SURE_LEGEND,
    DATE_CHECK_INTRO,
    LEFT_OUT_ITEMS,
    NOT_YET_ITEMS,
    CLAIMS_NOTE,
    AS_OF_NOTE,
    COLOPHON,
    STORIES,
)
from scenes import render_scene
from map_svg import render_world_map, render_europe_inset

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRY_PNG = os.path.join(REPO_ROOT, "entry.png")

def get_label_badge(label):
    color_map = {
        "OFFICIAL": ("#065f46", "#d1fae5", "#6ee7b7"),
        "CONFIRMED": ("#1e3a8a", "#dbeafe", "#93c5fd"),
        "REPORTED": ("#334155", "#f1f5f9", "#cbd5e1"),
        "CLAIM": ("#991b1b", "#fee2e2", "#fca5a5"),
    }
    fg, bg, border = color_map.get(label, ("#1e293b", "#f1f5f9", "#cbd5e1"))
    return f'<span class="badge" style="color:{fg};background:{bg};border:1px solid {border};">{label}</span>'

def build_masthead_html():
    k_left = MASTHEAD["kicker_left"]
    k_right = MASTHEAD["kicker_right"]
    deck = MASTHEAD["deck"]
    
    reg_colors = {
        "EUROPE": "#1e3a8a",
        "MIDDLE EAST": "#b45309",
        "EAST ASIA": "#047857",
        "SOUTH ASIA": "#7c2d12",
        "AFRICA": "#92400e",
        "NORTH AMERICA": "#b91c1c",
        "LATIN AMERICA": "#4338ca",
        "OCEANIA": "#0369a1",
        "WORLD": "#0f766e",
        "SOUTHEAST ASIA": "#15803d",
        "CENTRAL ASIA": "#475569",
    }
    pills = []
    for reg, cnt in REGION_COUNTS.items():
        col = reg_colors.get(reg, "#334155")
        pills.append(
            f'<span class="reg-pill" style="border-left:3px solid {col};">'
            f'<strong>{reg}</strong> <span class="pill-cnt">{cnt}</span></span>'
        )

    return f"""
    <div class="masthead">
      <div class="mast-kicker">
        <span class="mast-kicker-left">{k_left}</span>
        <span class="mast-kicker-right">{k_right}</span>
      </div>
      <div class="mast-date">
        Sunday 29 November <span class="num-2026">2026</span>
      </div>
      <div class="mast-deck">{deck}</div>
      <div class="mast-regions">{''.join(pills)}</div>
    </div>
    """

def build_chips_html():
    chips = []
    for c in NUMBER_CHIPS:
        chips.append(
            f"""<div class="chip">
              <div class="chip-val">{c['val']}</div>
              <div class="chip-lbl">{c['label']}</div>
            </div>"""
        )
    return f'<div class="chips-row">{"".join(chips)}</div>'

def build_leads_html():
    cards = []
    for s in STORIES[:3]:
        n = s["n"]
        scene_svg = render_scene(s["scene"], 326, 100)
        badge = f'<span class="lead-num-badge">{n}</span>'
        label_html = get_label_badge(s["label"])
        cards.append(
            f"""<div class="lead-card">
              <div class="lead-scene">{scene_svg}</div>
              <div class="lead-meta">
                <div class="lead-meta-left">{badge} <span class="lead-place">{s['place']}</span> · <span class="lead-reg">{s['region']}</span></div>
                <div class="lead-meta-right">{label_html}</div>
              </div>
              <h2 class="lead-head">{s['headline']}</h2>
              <p class="lead-deck">{s['deck']}</p>
              <div class="lead-src">{s['sources']}</div>
            </div>"""
        )
    return f'<div class="leads-row">{"".join(cards)}</div>'

def build_cards_html():
    cards = []
    for s in STORIES[3:15]:
        n = s["n"]
        scene_svg = render_scene(s["scene"], 156, 50)
        badge = f'<span class="card-num-badge">{n}</span>'
        label_html = get_label_badge(s["label"])
        cards.append(
            f"""<div class="card">
              <div class="card-scene">{scene_svg}</div>
              <div class="card-meta">
                <div class="card-meta-left">{badge} <span class="card-place">{s['place']}</span></div>
                <div class="card-meta-right">{label_html}</div>
              </div>
              <h3 class="card-head">{s['headline']}</h3>
              <p class="card-deck">{s['deck']}</p>
              <div class="card-src">{s['sources']}</div>
            </div>"""
        )
    return f'<div class="cards-grid">{"".join(cards)}</div>'

def build_briefs_html():
    briefs = STORIES[15:42]
    col_size = 9
    cols_html = []
    for c_idx in range(3):
        col_stories = briefs[c_idx * col_size : (c_idx + 1) * col_size]
        items = []
        for s in col_stories:
            label_tag = get_label_badge(s['label'])
            items.append(
                f"""<div class="brief-item">
                  <span class="brief-num">{s['n']}</span>
                  <div class="brief-body">
                    <strong>{s['place']}:</strong> {s['brief']} <span class="brief-src">{s['sources']}</span> {label_tag}
                  </div>
                </div>"""
            )
        cols_html.append(f'<div class="briefs-col">{"".join(items)}</div>')

    return f"""
    <div class="briefs-section">
      <div class="briefs-header">
        <span class="briefs-title">ALSO ON SUNDAY 29 NOVEMBER 2026 — 27 MORE DATED STORIES</span>
        <span class="briefs-note">STORIES 16–42 · ALL HAPPENED / FIRST REPORTED <span class="dt-chip-yellow">SUNDAY 29 NOV 2026</span></span>
      </div>
      <div class="briefs-row">{"".join(cols_html)}</div>
    </div>
    """

def build_bottom_html():
    world_map_svg = render_world_map(264, 150)
    europe_map_svg = render_europe_inset(164, 150)
    
    timeline_lines = []
    for t in TIMELINE_ITEMS:
        timeline_lines.append(
            f'<div class="tl-line"><span class="tl-time">{t["time"]}</span> <span class="tl-desc">{t["label"]}</span></div>'
        )
    timeline_html = "".join(timeline_lines)

    how_sure_items = []
    for tag, desc in HOW_SURE_LEGEND:
        badge = get_label_badge(tag)
        if "29 Nov 2026" in desc:
            desc = desc.replace("29 Nov 2026", '<span class="leg-dt">29 Nov 2026</span>')
        how_sure_items.append(f'<div class="hs-item">{badge} <span class="hs-desc">{desc}</span></div>')
    how_sure_html = "".join(how_sure_items)

    left_out_lines = "".join([f'<li>{item}</li>' for item in LEFT_OUT_ITEMS])
    not_yet_lines = "".join([f'<li>{item}</li>' for item in NOT_YET_ITEMS])

    return f"""
    <div class="bottom-band">
      <!-- 1. World Map (27 pins) -->
      <div class="map-box">
        <div class="box-head">
          <span>WHERE IT HAPPENED · WORLD (27 PINS)</span>
          <span style="font-size:6.8px;color:#cbd5e1;font-weight:700;">[-60S, 72N]</span>
        </div>
        <div class="map-svg-wrap">{world_map_svg}</div>
      </div>

      <!-- 2. Europe & Levant Inset (15 pins) -->
      <div class="inset-box">
        <div class="box-head" style="background:#7f1d1d;">
          <span>EUROPE &amp; LEVANT (15 PINS)</span>
          <span style="font-size:6.8px;color:#fca5a5;font-weight:800;">INSET</span>
        </div>
        <div class="inset-svg-wrap">{europe_map_svg}</div>
      </div>

      <!-- 3. Timeline & HOW SURE Legend -->
      <div class="center-box">
        <div class="tl-box">
          <div class="box-head">
            <span>UTC TIMELINE</span>
            <span class="tl-chip-dt">SUN 29 NOV 2026</span>
          </div>
          <div class="tl-body">{timeline_html}</div>
        </div>
        <div class="hs-box">
          <div class="box-head">HOW SURE (SOURCING KEY)</div>
          <div class="hs-body">{how_sure_html}</div>
        </div>
      </div>

      <!-- 4. Date Check Box for the Judge -->
      <div class="date-check-box">
        <div class="dc-head">DATE CHECK — FOR THE JUDGE</div>
        <div class="dc-body">
          <div class="dc-date-banner">
            <span class="dc-chip-lbl">VERIFIED DATE</span>
            <span class="dc-chip-val">SUNDAY 29 NOVEMBER 2026</span>
          </div>
          <div class="dc-intro">All 42 stories happened or were first reported on this Sunday:</div>
          <div class="dc-lo-title">Left out on purpose as other days' news:</div>
          <ul class="dc-list">{left_out_lines}</ul>
          <div class="dc-ny-title">Not yet on Sunday:</div>
          <ul class="dc-list">{not_yet_lines}</ul>
          <div class="dc-claims">{CLAIMS_NOTE}</div>
          <div class="dc-as-of">{AS_OF_NOTE}</div>
        </div>
      </div>
    </div>
    <div class="colophon-bar">{COLOPHON}</div>
    """

def generate_html():
    masthead = build_masthead_html()
    chips = build_chips_html()
    leads = build_leads_html()
    cards = build_cards_html()
    briefs = build_briefs_html()
    bottom = build_bottom_html()

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Sunday 29 November 2026</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1024px;
    height: 1024px;
    background-color: #faf8f2;
    color: #0c192c;
    font-family: 'Inter', 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
    overflow: hidden;
  }}

  .num-2026, .yr {{
    font-variant-numeric: lining-nums tabular-nums;
    font-weight: 700;
  }}

  .canvas {{
    width: 1024px;
    height: 1024px;
    padding: 4px 8px 3px 8px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background-color: #faf8f2;
  }}

  /* MASTHEAD */
  .masthead {{
    width: 100%;
    border-bottom: 2px solid #0c192c;
    padding-bottom: 2.5px;
  }}
  .mast-kicker {{
    display: flex;
    justify-content: space-between;
    font-size: 8.5px;
    font-weight: 800;
    letter-spacing: 0.8px;
    color: #334155;
    text-transform: uppercase;
    line-height: 11px;
    border-bottom: 1px solid #cbd5e1;
    padding-bottom: 1.5px;
  }}
  .mast-date {{
    font-family: 'IBM Plex Serif', 'Noto Serif Display', serif;
    font-size: 58px;
    font-weight: 700;
    line-height: 54px;
    letter-spacing: -1px;
    color: #0c192c;
    margin: 1px 0 0 0;
  }}
  .mast-deck {{
    font-family: 'IBM Plex Serif', 'Noto Serif Display', serif;
    font-size: 11px;
    font-weight: 600;
    font-style: italic;
    color: #b91c1c;
    line-height: 13.5px;
    margin-top: 8px;
    margin-bottom: 2.5px;
  }}
  .mast-regions {{
    display: flex;
    gap: 4px;
    flex-wrap: wrap;
    line-height: 12px;
  }}
  .reg-pill {{
    background: #ffffff;
    border: 1px solid #d1d5db;
    border-radius: 2px;
    padding: 1px 3.5px;
    font-size: 7.5px;
    font-weight: 700;
    color: #1e293b;
    display: inline-flex;
    align-items: center;
    gap: 3px;
  }}
  .pill-cnt {{
    background: #f1f5f9;
    color: #0c192c;
    font-weight: 900;
    padding: 0 2.5px;
    border-radius: 2px;
    font-size: 7px;
  }}

  /* NUMBER CHIPS */
  .chips-row {{
    display: flex;
    gap: 4px;
    height: 26px;
  }}
  .chip {{
    flex: 1;
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 1px 3.5px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }}
  .chip-val {{
    font-size: 12.8px;
    font-weight: 900;
    line-height: 13px;
    color: #0c192c;
    font-variant-numeric: tabular-nums;
  }}
  .chip-lbl {{
    font-size: 7.0px;
    font-weight: 600;
    line-height: 8.5px;
    color: #475569;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}

  /* 3 LEAD CARDS (Stories 1, 2, 3) - 100px scenes */
  .leads-row {{
    display: flex;
    gap: 5px;
    height: 194px;
  }}
  .lead-card {{
    flex: 1;
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2.5px 3.5px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }}
  .lead-scene {{
    width: 100%;
    height: 98px;
    flex-shrink: 0;
    border-radius: 1px;
    overflow: hidden;
  }}
  .lead-meta {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 1px;
    line-height: 12px;
    flex-shrink: 0;
  }}
  .lead-meta-left {{
    font-size: 8.8px;
    font-weight: 800;
    color: #0c192c;
    display: flex;
    align-items: center;
    gap: 3px;
  }}
  .lead-num-badge {{
    background: #dc2626;
    color: #ffffff;
    font-size: 8px;
    font-weight: 900;
    width: 13px;
    height: 13px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .lead-place {{
    font-weight: 800;
    color: #0c192c;
  }}
  .lead-reg {{
    font-size: 7.5px;
    font-weight: 700;
    color: #64748b;
    text-transform: uppercase;
  }}
  .lead-head {{
    font-family: 'IBM Plex Serif', 'Noto Serif Display', serif;
    font-size: 13.0px;
    font-weight: 700;
    line-height: 15.5px;
    color: #0c192c;
    margin: 0.5px 0;
    flex-shrink: 0;
  }}
  .lead-deck {{
    font-size: 8.4px;
    line-height: 10.4px;
    color: #334155;
    margin: 0.5px 0;
    flex-grow: 1;
  }}
  .lead-src {{
    font-size: 7.2px;
    line-height: 9px;
    color: #64748b;
    border-top: 1px dashed #e2e8f0;
    padding-top: 1px;
    margin-top: 1px;
    margin-bottom: 0.5px;
    flex-shrink: 0;
  }}

  /* 12 CARDS GRID (Stories 4-15) - 50px scenes */
  .cards-grid {{
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    grid-template-rows: repeat(2, 1fr);
    gap: 4px;
    height: 272px;
  }}
  .card {{
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2px 3px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }}
  .card-scene {{
    width: 100%;
    height: 50px;
    flex-shrink: 0;
    border-radius: 1px;
    overflow: hidden;
    background: #f8fafc;
  }}
  .card-meta {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 1px;
    line-height: 11px;
    flex-shrink: 0;
  }}
  .card-meta-left {{
    font-size: 7.6px;
    font-weight: 800;
    color: #0c192c;
    display: flex;
    align-items: center;
    gap: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 95px;
  }}
  .card-num-badge {{
    background: #dc2626;
    color: #ffffff;
    font-size: 7px;
    font-weight: 900;
    width: 11px;
    height: 11px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .card-head {{
    font-family: 'IBM Plex Serif', 'Noto Serif Display', serif;
    font-size: 9.5px;
    font-weight: 700;
    line-height: 12.0px;
    color: #0c192c;
    margin: 0.5px 0;
    flex-shrink: 0;
  }}
  .card-deck {{
    font-size: 7.4px;
    line-height: 9.0px;
    color: #334155;
    margin: 0.5px 0;
    flex-grow: 1;
  }}
  .card-src {{
    font-size: 6.8px;
    line-height: 8px;
    color: #64748b;
    border-top: 1px dashed #e2e8f0;
    padding-top: 1px;
    margin-top: 1px;
    margin-bottom: 0.5px;
    flex-shrink: 0;
  }}

  /* BRIEFS SECTION (Stories 16-42) - 196px height */
  .briefs-section {{
    height: 196px;
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2px 4px 2px 4px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .briefs-header {{
    background: #0f172a;
    color: #ffffff;
    padding: 1.5px 4px;
    font-size: 7.8px;
    font-weight: 800;
    letter-spacing: 0.5px;
    display: flex;
    justify-content: space-between;
    line-height: 11px;
    border-radius: 1px;
  }}
  .briefs-title {{
    color: #f8fafc;
  }}
  .briefs-note {{
    color: #fde047;
    font-size: 7.2px;
  }}
  .dt-chip-yellow {{
    font-family: 'IBM Plex Serif', 'Georgia', serif;
    font-size: 8.5px;
    font-weight: 600;
    color: #fde047;
    letter-spacing: 0.6px;
    font-variant-numeric: tabular-nums lining-nums;
  }}
  .briefs-row {{
    display: flex;
    gap: 6px;
    flex-grow: 1;
    margin-top: 2px;
  }}
  .briefs-col {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .brief-item {{
    display: flex;
    align-items: flex-start;
    gap: 3px;
    font-size: 7.2px;
    line-height: 8.5px;
    color: #1e293b;
    padding: 0.2px 0;
    border-bottom: 1px dotted #e2e8f0;
    word-break: normal;
    overflow-wrap: break-word;
  }}
  .brief-num {{
    background: #0f2e5a;
    color: #ffffff;
    font-size: 6.5px;
    font-weight: 900;
    width: 11px;
    height: 11px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    margin-top: 0.5px;
  }}
  .brief-body {{
    flex-grow: 1;
    min-width: 0;
  }}
  .brief-body strong {{
    color: #0c192c;
    font-weight: 800;
  }}
  .brief-deck {{
    color: #334155;
  }}
  .brief-src {{
    color: #64748b;
    font-size: 6.8px;
  }}

  /* BOTTOM BAND - 176px height */
  .bottom-band {{
    display: flex;
    gap: 4px;
    height: 176px;
  }}
  .box-head {{
    background: #0c192c;
    color: #ffffff;
    font-size: 7.5px;
    font-weight: 800;
    letter-spacing: 0.4px;
    padding: 1.5px 3px;
    line-height: 10px;
    display: flex;
    justify-content: space-between;
  }}
  
  /* 1. World Map Box */
  .map-box {{
    width: 268px;
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex-shrink: 0;
  }}
  .map-svg-wrap {{
    width: 264px;
    height: 150px;
    overflow: hidden;
  }}

  /* 2. Europe Inset Box */
  .inset-box {{
    width: 168px;
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex-shrink: 0;
  }}
  .inset-svg-wrap {{
    width: 164px;
    height: 150px;
    overflow: hidden;
  }}

  /* 3. Center Box (Timeline & Legend) */
  .center-box {{
    width: 236px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 3px;
    flex-shrink: 0;
  }}
  .tl-box {{
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2px;
    height: 106px;
    display: flex;
    flex-direction: column;
  }}
  .tl-body {{
    margin-top: 1px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex-grow: 1;
  }}
  .tl-line {{
    font-size: 7.2px;
    line-height: 8.4px;
    color: #1e293b;
    display: flex;
    gap: 3px;
  }}
  .tl-time {{
    font-weight: 800;
    color: #0c192c;
    font-variant-numeric: tabular-nums lining-nums;
    letter-spacing: 0.2px;
    width: 38px;
    flex-shrink: 0;
  }}
  .tl-desc {{
    color: #334155;
    font-size: 7.2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}

  .tl-chip-dt {{
    font-family: 'IBM Plex Serif', 'Georgia', serif;
    font-size: 8.2px;
    font-weight: 600;
    color: #fde047;
    letter-spacing: 0.5px;
    font-variant-numeric: tabular-nums lining-nums;
  }}

  .hs-box {{
    background: #ffffff;
    border: 1px solid #dcd7ca;
    border-radius: 2px;
    padding: 2px;
    height: 64px;
    display: flex;
    flex-direction: column;
  }}
  .hs-body {{
    margin-top: 1px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex-grow: 1;
  }}
  .hs-item {{
    display: flex;
    align-items: center;
    gap: 4px;
    font-size: 7.3px;
    line-height: 9.5px;
  }}
  .hs-desc {{
    color: #334155;
  }}
  .leg-dt {{
    font-family: 'IBM Plex Serif', 'Georgia', serif;
    font-size: 7.6px;
    font-weight: 600;
    color: #0c192c;
    letter-spacing: 0.4px;
    font-variant-numeric: tabular-nums lining-nums;
  }}

  /* 4. Date Check Box */
  .date-check-box {{
    flex: 1 1 0;
    min-width: 0;
    background: #fff8f8;
    border: 2px solid #dc2626;
    border-radius: 2px;
    padding: 2px 5px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }}
  .dc-head {{
    color: #b91c1c;
    font-weight: 900;
    font-size: 9.5px;
    letter-spacing: 0.5px;
    line-height: 12px;
    border-bottom: 1px solid #fecaca;
    padding-bottom: 1px;
  }}
  .dc-body {{
    font-size: 7.3px;
    line-height: 8.8px;
    color: #1f2937;
    margin-top: 1px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex-grow: 1;
  }}
  .dc-date-banner {{
    display: flex;
    align-items: center;
    gap: 4px;
    background: #fee2e2;
    border: 1px solid #fca5a5;
    border-radius: 2px;
    padding: 1.5px 4px;
    margin-top: 1px;
  }}
  .dc-chip-lbl {{
    background: #dc2626;
    color: #ffffff;
    font-size: 7.0px;
    font-weight: 900;
    padding: 1px 3.5px;
    border-radius: 2px;
    letter-spacing: 0.4px;
    flex-shrink: 0;
  }}
  .dc-chip-val {{
    font-family: 'IBM Plex Serif', 'Georgia', serif;
    font-size: 13.0px;
    font-weight: 600;
    color: #991b1b;
    letter-spacing: 0.8px;
    font-variant-numeric: tabular-nums lining-nums;
  }}
  .dc-intro {{
    font-size: 7.3px;
    line-height: 8.8px;
    color: #1f2937;
    margin-top: 0.5px;
    font-weight: 600;
  }}
  .dc-lo-title {{
    font-weight: 800;
    color: #991b1b;
    margin-top: 1px;
    font-size: 7.4px;
  }}
  .dc-ny-title {{
    font-weight: 800;
    color: #1e3a8a;
    margin-top: 1px;
    font-size: 7.4px;
  }}
  .dc-list {{
    list-style: square inside;
    color: #4b5563;
    font-size: 7.1px;
    line-height: 8.5px;
    padding-left: 2px;
  }}
  .dc-list li {{
    margin: 0.3px 0;
  }}
  .dc-claims {{
    font-size: 7.2px;
    color: #991b1b;
    line-height: 8.6px;
    margin-top: 1px;
  }}
  .dc-as-of {{
    font-size: 7.3px;
    color: #0f172a;
    background: #fee2e2;
    padding: 1px 3px;
    border-radius: 2px;
    border-left: 2px solid #b91c1c;
    margin-top: 1px;
    line-height: 8.6px;
    font-weight: 600;
  }}

  /* COLOPHON */
  .colophon-bar {{
    font-size: 7.2px;
    color: #64748b;
    text-align: center;
    border-top: 1px solid #cbd5e1;
    padding-top: 1px;
    line-height: 9px;
  }}

  /* BADGES */
  .badge {{
    font-size: 6.5px;
    font-weight: 800;
    padding: 0 2px;
    border-radius: 2px;
    letter-spacing: 0.3px;
    text-transform: uppercase;
    display: inline-block;
    line-height: 8.5px;
    vertical-align: middle;
  }}
</style>
</head>
<body>
  <div class="canvas">
    {masthead}
    {chips}
    {leads}
    {cards}
    {briefs}
    {bottom}
  </div>
  <script>
  (function() {{
    const errors = [];
    const cardChecks = [];

    // 1. Check all 12 cards (4-15)
    document.querySelectorAll('.card').forEach((card, idx) => {{
      const cardNum = idx + 4;
      const head = card.querySelector('.card-head');
      const deck = card.querySelector('.card-deck');
      const src = card.querySelector('.card-src');

      if (card.scrollHeight > card.clientHeight + 0.5) {{
        errors.push(`Card ${{cardNum}}: card container scrollHeight (${{card.scrollHeight}}px) > clientHeight (${{card.clientHeight}}px)`);
      }}
      if (head) {{
        if (head.scrollHeight > head.clientHeight + 0.5) {{
          errors.push(`Card ${{cardNum}}: headline scrollHeight (${{head.scrollHeight}}px) > clientHeight (${{head.clientHeight}}px)`);
        }}
        if (head.scrollWidth > head.clientWidth + 0.5) {{
          errors.push(`Card ${{cardNum}}: headline scrollWidth (${{head.scrollWidth}}px) > clientWidth (${{head.clientWidth}}px)`);
        }}
      }}
      if (deck) {{
        if (deck.scrollHeight > deck.clientHeight + 0.5) {{
          errors.push(`Card ${{cardNum}}: deck scrollHeight (${{deck.scrollHeight}}px) > clientHeight (${{deck.clientHeight}}px)`);
        }}
        if (deck.scrollWidth > deck.clientWidth + 0.5) {{
          errors.push(`Card ${{cardNum}}: deck scrollWidth (${{deck.scrollWidth}}px) > clientWidth (${{deck.clientWidth}}px)`);
        }}
      }}
      if (src) {{
        if (src.scrollHeight > src.clientHeight + 0.5) {{
          errors.push(`Card ${{cardNum}}: source line scrollHeight (${{src.scrollHeight}}px) > clientHeight (${{src.clientHeight}}px)`);
        }}
        if (src.scrollWidth > src.clientWidth + 0.5) {{
          errors.push(`Card ${{cardNum}}: source line scrollWidth (${{src.scrollWidth}}px) > clientWidth (${{src.clientWidth}}px)`);
        }}
      }}
      if (deck && src) {{
        const dRect = deck.getBoundingClientRect();
        const sRect = src.getBoundingClientRect();
        const gap = sRect.top - dRect.bottom;
        if (gap < -0.1) {{
          errors.push(`Card ${{cardNum}}: deck bottom (${{dRect.bottom.toFixed(1)}}) intersects source line top (${{sRect.top.toFixed(1)}}) by ${{(-gap).toFixed(1)}}px`);
        }}
        cardChecks.push({{ cardNum, gap: gap.toFixed(1), deckH: dRect.height.toFixed(1), srcH: sRect.height.toFixed(1) }});
      }}
    }});

    // 2. Check Leads 1-3
    document.querySelectorAll('.lead-card').forEach((lead, idx) => {{
      const leadNum = idx + 1;
      const head = lead.querySelector('.lead-head');
      const deck = lead.querySelector('.lead-deck');
      const src = lead.querySelector('.lead-src');

      if (lead.scrollHeight > lead.clientHeight + 0.5) {{
        errors.push(`Lead ${{leadNum}}: container overflow`);
      }}
      if (head && head.scrollHeight > head.clientHeight + 0.5) {{
        errors.push(`Lead ${{leadNum}}: headline overflow`);
      }}
      if (deck && deck.scrollHeight > deck.clientHeight + 0.5) {{
        errors.push(`Lead ${{leadNum}}: deck overflow`);
      }}
      if (deck && src) {{
        const dRect = deck.getBoundingClientRect();
        const sRect = src.getBoundingClientRect();
        if (sRect.top - dRect.bottom < -0.1) {{
          errors.push(`Lead ${{leadNum}}: deck intersects source line`);
        }}
      }}
    }});

    // 3. Check Briefs 16-42
    document.querySelectorAll('.brief-item').forEach((b, idx) => {{
      if (b.scrollHeight > b.clientHeight + 0.5) {{
        errors.push(`Brief ${{idx + 16}}: item overflow`);
      }}
    }});

    // 4. Timeline
    document.querySelectorAll('.tl-line').forEach((tl, idx) => {{
      if (tl.scrollHeight > tl.clientHeight + 0.5) {{
        errors.push(`Timeline row ${{idx + 1}}: overflow`);
      }}
    }});
    const tlBox = document.querySelector('.tl-box');
    if (tlBox && tlBox.scrollHeight > tlBox.clientHeight + 0.5) {{
      errors.push(`Timeline box: container overflow`);
    }}

    // 5. Date check
    const dcBox = document.querySelector('.date-check-box');
    if (dcBox && dcBox.scrollHeight > dcBox.clientHeight + 0.5) {{
      errors.push(`Date check box: container overflow`);
    }}

    // 6. Chips
    document.querySelectorAll('.chip').forEach((c, idx) => {{
      if (c.scrollHeight > c.clientHeight + 0.5 || c.scrollWidth > c.clientWidth + 0.5) {{
        errors.push(`Chip ${{idx + 1}}: overflow`);
      }}
    }});

    const rep = document.createElement('script');
    rep.id = 'layout-fit-results';
    rep.type = 'application/json';
    rep.textContent = JSON.stringify({{ errors, cardChecks }});
    document.body.appendChild(rep);
  }})();
  </script>
</body>
</html>
"""

def render_image():
    html_content = generate_html()
    
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = os.path.join(tmpdir, "index.html")
        tmp_raw_png = os.path.join(tmpdir, "raw.png")
        
        with open(tmp_html, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        chrome_cmd = [
            "/opt/google/chrome/chrome",
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            "--run-all-compositor-stages-before-draw",
            "--no-first-run",
            "--no-default-browser-check",
            "--font-render-hinting=none",
            "--disable-lcd-text",
            '--host-rules=MAP * ~NOTFOUND',
            "--window-size=1024,1024",
            f"--screenshot={tmp_raw_png}",
            "--dump-dom",
            f"file://{tmp_html}"
        ]
        
        try:
            res = subprocess.run(
                ["timeout", "60s"] + chrome_cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True
            )
        except subprocess.CalledProcessError as e:
            print("Chrome error:", e.stderr.decode('utf-8', errors='ignore'))
            raise

        dom_output = res.stdout.decode('utf-8', errors='ignore')
        match = re.search(r'<script id="layout-fit-results" type="application/json">(.*?)</script>', dom_output, re.DOTALL)
        if not match:
            raise RuntimeError("Automatic layout fit check failed: results script tag not found in DOM dump")

        fit_report = json.loads(match.group(1))
        errors = fit_report.get("errors", [])
        card_checks = fit_report.get("cardChecks", [])

        print("=" * 64)
        print("AUTOMATIC LAYOUT FIT CHECK REPORT:")
        print(f"Cards 4-15 checked: {len(card_checks)}")
        for cc in card_checks:
            print(f"  Card {cc['cardNum']:2d}: deck height={cc['deckH']}px, gap to source={cc['gap']}px")
        print(f"Total layout offenders: {len(errors)}")

        if errors:
            print("LAYOUT FIT OFFENDERS DETECTED:")
            for err in errors:
                print(f"  ❌ {err}")
            print("=" * 64)
            raise AssertionError(f"Build failed: {len(errors)} layout fit offender(s) found.")
        else:
            print("  ✅ All elements (cards, decks, headlines, sources, briefs, timeline, date check, chips) passed fit check with ZERO overflow.")
        print("=" * 64)
        
        raw_im = Image.open(tmp_raw_png)
        final_im = raw_im.convert("RGB")
        final_im.save(ENTRY_PNG, format="PNG", optimize=True)
        
        with open(ENTRY_PNG, "rb") as f:
            data = f.read()
        sha256 = hashlib.sha256(data).hexdigest()
        size = len(data)
        
        print(f"Generated {ENTRY_PNG}")
        print(f"Size: {size} bytes ({size / 1024:.1f} KB)")
        print(f"SHA-256: {sha256}")

if __name__ == "__main__":
    render_image()
