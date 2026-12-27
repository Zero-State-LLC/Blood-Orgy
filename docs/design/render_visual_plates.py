#!/usr/bin/env python3
"""Deterministic Swiss-Optical visual benchmark plate generator for Blood-Orgy.

Generates 4 flat, anti-slop (deslop-ui) 1920x1080 PNG concept art plates via
headless Chromium from pure HTML/SVG sources:
  01-swarmsight-daylight-viewport.png
  02-swarmsight-obsidian-night.png
  03-cursor-physics-and-yield-field.png
  04-capability-architecture-diagram.png

No gradients, no glows, no sparkle icons, no pulsing dots, and zero occurrences
of "Mission Control" or "Blood" in Plates 01 and 02.
"""

from __future__ import annotations

import argparse
import math
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

# Swiss-Optical dual-polarity palette tokens
DAY = {
    "ground": "#ECEFF3",
    "surface": "#FFFFFF",
    "surface_alt": "#F4F6F9",
    "hairline": "#D2D8E2",
    "hairline_strong": "#B4BDCB",
    "ink": "#0D1520",
    "ink_sec": "#4A5568",
    "ink_muted": "#64748B",
    "cobalt": "#1B5CFF",
    "cobalt_soft": "#E8EFFF",
    "amber": "#D97706",
    "amber_soft": "#FEF3E2",
    "emerald": "#10B981",
    "emerald_soft": "#E6F7F1",
    "crimson": "#DC2626",
    "crimson_soft": "#FDECEC",
}

NIGHT = {
    "ground": "#0B1018",
    "surface": "#121926",
    "surface_alt": "#182132",
    "hairline": "#253046",
    "hairline_strong": "#33415C",
    "ink": "#E8EEF7",
    "ink_sec": "#9AA8BF",
    "ink_muted": "#6E7E98",
    "cobalt": "#2E74FF",
    "sky": "#7AA2FF",
    "cobalt_soft": "#162442",
    "amber": "#F59E0B",
    "amber_soft": "#2C2211",
    "emerald": "#10B981",
    "emerald_soft": "#0F2921",
    "crimson": "#DC2626",
    "crimson_soft": "#2B1416",
}

BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1920px;
  height: 1080px;
  overflow: hidden;
  font-family: "Inter", "Liberation Sans", "DejaVu Sans", "Helvetica Neue", Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  text-rendering: geometricPrecision;
}
.mono {
  font-family: "JetBrains Mono", "Liberation Mono", "DejaVu Sans Mono", ui-monospace, monospace;
  font-variant-numeric: tabular-nums;
}
"""


def cursor_svg(x: float, y: float, color: str, outline: str, label: str, label_bg: str, label_fg: str, dx: float = 18, dy: float = 18) -> str:
    return f"""
    <g transform="translate({x:.1f},{y:.1f})">
      <path d="M0,0 L0,20 L5.4,15.4 L9.2,23.2 L12.2,21.8 L8.5,14.1 L15.5,13.6 Z"
            fill="{color}" stroke="{outline}" stroke-width="1.5" stroke-linejoin="miter"/>
      <rect x="{dx:.1f}" y="{dy:.1f}" width="{max(52, len(label)*8.2+14):.1f}" height="22" rx="2"
            fill="{label_bg}" stroke="{color}" stroke-width="1"/>
      <text x="{dx+7:.1f}" y="{dy+15:.1f}" fill="{label_fg}"
            font-family="Liberation Mono, DejaVu Sans Mono, monospace" font-size="11.5" font-weight="600">{label}</text>
    </g>
    """


def plate_01_daylight_viewport() -> str:
    c = DAY
    # Coordinates inside the 1440x860 viewport canvas
    # AI-01 active lease on Tax ID input (center 580, 468)
    # AI-02 inspecting invoice table row 3 (995, 422)
    # AI-03 yielding around AI-01 Kerr ring (480, 390 -> curving around 580,468)
    # AI-04 waiting on Save changes approval gate (700, 682)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Swarmsight Daylight Viewport</title>
<style>
{BASE_CSS}
body {{
  background: {c['ground']};
  color: {c['ink']};
  display: flex;
  flex-direction: column;
}}
.topbar {{
  height: 54px;
  background: {c['surface']};
  border-bottom: 1px solid {c['hairline']};
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  padding: 0 24px;
  flex-shrink: 0;
}}
.brand {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 15px;
  font-weight: 600;
  letter-spacing: -0.01em;
}}
.segmented {{
  display: inline-flex;
  border: 1px solid {c['hairline']};
  border-radius: 3px;
  background: {c['surface_alt']};
  overflow: hidden;
}}
.seg {{
  height: 32px;
  padding: 0 18px;
  display: flex;
  align-items: center;
  font-size: 13px;
  font-weight: 500;
  color: {c['ink_sec']};
  border-right: 1px solid {c['hairline']};
}}
.seg:last-child {{ border-right: none; }}
.seg.active {{
  background: {c['ink']};
  color: {c['surface']};
}}
.topbar-right {{
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 14px;
}}
.room-id {{
  font-size: 12px;
  color: {c['ink_muted']};
}}
.btn-sec {{
  height: 32px;
  padding: 0 14px;
  border: 1px solid {c['hairline_strong']};
  border-radius: 3px;
  background: {c['surface']};
  color: {c['ink']};
  font-size: 12.5px;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
}}
.workspace {{
  flex: 1;
  display: flex;
  min-height: 0;
}}
.canvas-wrap {{
  flex: 1;
  padding: 28px 32px 24px 32px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  position: relative;
}}
.viewport-frame {{
  width: 1490px;
  height: 874px;
  background: {c['surface']};
  border: 1px solid {c['hairline_strong']};
  position: relative;
  overflow: hidden;
}}
.browser-bar {{
  height: 40px;
  background: {c['surface_alt']};
  border-bottom: 1px solid {c['hairline']};
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 18px;
}}
.url-pill {{
  font-size: 12px;
  color: {c['ink_sec']};
  background: {c['surface']};
  border: 1px solid {c['hairline']};
  padding: 4px 14px;
  border-radius: 2px;
  width: 480px;
}}
.app-body {{
  display: grid;
  grid-template-columns: 220px 1fr 480px;
  height: 834px;
}}
.app-nav {{
  border-right: 1px solid {c['hairline']};
  padding: 28px 20px;
  background: #FAFBFD;
}}
.app-nav-title {{
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 24px;
  color: {c['ink']};
}}
.app-nav-item {{
  font-size: 13px;
  color: {c['ink_sec']};
  padding: 9px 10px;
  border-radius: 2px;
  margin-bottom: 4px;
}}
.app-nav-item.current {{
  background: {c['cobalt_soft']};
  color: {c['cobalt']};
  font-weight: 500;
}}
.app-main {{
  padding: 36px 40px;
  border-right: 1px solid {c['hairline']};
}}
.app-h1 {{
  font-size: 22px;
  font-weight: 600;
  letter-spacing: -0.02em;
  margin-bottom: 28px;
}}
.field {{
  margin-bottom: 24px;
}}
.field label {{
  display: block;
  font-size: 12.5px;
  font-weight: 500;
  color: {c['ink_sec']};
  margin-bottom: 7px;
}}
.input {{
  height: 40px;
  border: 1px solid {c['hairline_strong']};
  border-radius: 2px;
  padding: 0 12px;
  display: flex;
  align-items: center;
  font-size: 13.5px;
  color: {c['ink']};
  background: {c['surface']};
}}
.input.leased {{
  border: 2px solid {c['cobalt']};
  background: #F6F9FF;
}}
.form-row {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}}
.app-actions {{
  margin-top: 34px;
  padding-top: 24px;
  border-top: 1px solid {c['hairline']};
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 12px;
}}
.app-save {{
  height: 38px;
  padding: 0 20px;
  border: 1px solid {c['amber']};
  background: {c['amber_soft']};
  color: {c['ink']};
  border-radius: 2px;
  font-size: 13px;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
}}
.app-side {{
  padding: 36px 28px;
  background: {c['surface']};
}}
.side-heading {{
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 20px;
}}
table.inv {{
  width: 100%;
  border-collapse: collapse;
  font-size: 12.5px;
}}
table.inv th {{
  text-align: left;
  font-weight: 500;
  color: {c['ink_muted']};
  padding: 9px 8px;
  border-bottom: 1px solid {c['hairline_strong']};
}}
table.inv td {{
  padding: 13px 8px;
  border-bottom: 1px solid {c['hairline']};
  color: {c['ink']};
}}
table.inv tr.hl td {{
  background: {c['emerald_soft']};
}}
.plan-box {{
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid {c['hairline']};
}}
.plan-row {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 10px;
  font-size: 13px;
}}
.rail {{
  width: 300px;
  background: {c['surface_alt']};
  border-left: 1px solid {c['hairline']};
  padding: 24px 20px;
  display: flex;
  flex-direction: column;
  gap: 28px;
  flex-shrink: 0;
}}
.rail-section h2 {{
  font-size: 13px;
  font-weight: 600;
  color: {c['ink']};
  margin-bottom: 12px;
}}
.rail-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 9px 0;
  border-bottom: 1px solid {c['hairline']};
  font-size: 12.5px;
}}
.rail-row:last-child {{ border-bottom: none; }}
.rail-id {{
  display: flex;
  align-items: center;
  gap: 8px;
}}
.sq {{
  width: 8px;
  height: 8px;
  display: inline-block;
}}
.state-txt {{
  color: {c['ink_sec']};
  font-size: 12px;
}}
.state-warn {{
  color: {c['amber']};
  font-weight: 600;
  font-size: 12px;
}}
.decision-card {{
  border-top: 1px solid {c['hairline_strong']};
  padding-top: 12px;
}}
.decision-line {{
  font-size: 13px;
  line-height: 1.45;
  color: {c['ink']};
  margin-bottom: 14px;
}}
.decision-btns {{
  display: flex;
  gap: 10px;
}}
.btn-outline {{
  height: 32px;
  flex: 1;
  border: 1px solid {c['hairline_strong']};
  background: {c['surface']};
  color: {c['ink']};
  border-radius: 2px;
  font-size: 12.5px;
  font-weight: 500;
  display: flex;
  align-items: center;
  justify-content: center;
}}
.btn-outline.deny {{
  border-color: {c['crimson']};
  color: {c['crimson']};
}}
.canvas-footer {{
  width: 1490px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 10px;
  font-size: 11.5px;
  color: {c['ink_muted']};
}}
.directbar {{
  height: 58px;
  background: {c['surface']};
  border-top: 1px solid {c['hairline']};
  padding: 0 24px;
  display: flex;
  align-items: center;
  gap: 12px;
  flex-shrink: 0;
}}
.target-sel {{
  height: 36px;
  padding: 0 14px;
  border: 1px solid {c['hairline_strong']};
  border-radius: 3px;
  background: {c['surface_alt']};
  font-size: 13px;
  color: {c['ink']};
  display: flex;
  align-items: center;
  gap: 12px;
}}
.direct-input {{
  flex: 1;
  height: 36px;
  border: 1px solid {c['hairline']};
  border-radius: 3px;
  padding: 0 14px;
  display: flex;
  align-items: center;
  font-size: 13px;
  color: {c['ink_muted']};
  background: {c['surface']};
}}
.btn-primary {{
  height: 36px;
  padding: 0 22px;
  border-radius: 3px;
  background: {c['cobalt']};
  color: {c['surface']};
  font-size: 13px;
  font-weight: 500;
  display: flex;
  align-items: center;
}}
.overlay-svg {{
  position: absolute;
  inset: 0;
  width: 1490px;
  height: 874px;
  pointer-events: none;
}}
.badge-ex {{
  font-size: 11px;
  font-weight: 600;
  color: {c['amber']};
  background: {c['amber_soft']};
  border: 1px solid {c['amber']};
  padding: 2px 6px;
  border-radius: 2px;
}}
</style>
</head>
<body>
  <header class="topbar">
    <div class="brand">
      <svg width="20" height="20" viewBox="0 0 20 20">
        <rect x="2" y="2" width="16" height="16" fill="none" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="10" y1="0" x2="10" y2="5" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="10" y1="15" x2="10" y2="20" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="0" y1="10" x2="5" y2="10" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="15" y1="10" x2="20" y2="10" stroke="{c['ink']}" stroke-width="1.5"/>
        <rect x="8" y="8" width="4" height="4" fill="{c['cobalt']}"/>
      </svg>
      <span>Swarmsight</span>
    </div>
    <nav class="segmented">
      <div class="seg active">Viewport</div>
      <div class="seg">2D Map</div>
      <div class="seg">3D Strata</div>
    </nav>
    <div class="topbar-right">
      <span class="room-id mono">room:billing-audit</span>
      <div class="btn-sec">Pause all</div>
    </div>
  </header>

  <main class="workspace">
    <section class="canvas-wrap">
      <div class="viewport-frame">
        <div class="browser-bar">
          <div class="mono" style="font-size:11.5px;color:{c['ink_muted']}">1440 x 900</div>
          <div class="url-pill mono">https://app.northwind.local/settings/billing</div>
          <div class="mono" style="font-size:11.5px;color:{c['ink_muted']}">scale 1.00</div>
        </div>

        <div class="app-body">
          <aside class="app-nav">
            <div class="app-nav-title">Northwind</div>
            <div class="app-nav-item">Organization</div>
            <div class="app-nav-item">Members</div>
            <div class="app-nav-item current">Billing</div>
            <div class="app-nav-item">Audit log</div>
            <div class="app-nav-item">API keys</div>
          </aside>

          <div class="app-main">
            <h1 class="app-h1">Billing settings</h1>

            <div class="field">
              <label>Billing email</label>
              <div class="input">finance@northwind.example</div>
            </div>

            <div class="form-row">
              <div class="field">
                <label>Country</label>
                <div class="input">United States</div>
              </div>
              <div class="field">
                <label>Currency</label>
                <div class="input mono">USD</div>
              </div>
            </div>

            <div class="field" style="margin-top:8px">
              <label>Tax registration ID</label>
              <div class="input leased mono" data-anchor="tax-id">US-94-3810247</div>
            </div>

            <div class="field" style="margin-top:16px">
              <label>Promo code</label>
              <div class="input" data-anchor="promo" style="color:{c['ink_muted']}">Enter code</div>
            </div>

            <div class="app-actions">
              <div class="btn-outline" style="flex:0 0 96px;height:38px">Discard</div>
              <div class="app-save" data-anchor="save-btn">Save changes</div>
            </div>
          </div>

          <div class="app-side">
            <div class="side-heading">Recent invoices</div>
            <table class="inv">
              <thead>
                <tr><th>Invoice</th><th>Date</th><th>Amount</th><th>Status</th></tr>
              </thead>
              <tbody>
                <tr><td class="mono">INV-4091</td><td class="mono">2026-10-01</td><td class="mono">$240.00</td><td>Paid</td></tr>
                <tr><td class="mono">INV-4108</td><td class="mono">2026-11-01</td><td class="mono">$240.00</td><td>Paid</td></tr>
                <tr class="hl" data-anchor="inv-row"><td class="mono">INV-4129</td><td class="mono">2026-12-01</td><td class="mono">$240.00</td><td>Open</td></tr>
                <tr><td class="mono">INV-4140</td><td class="mono">2026-12-15</td><td class="mono">$48.00</td><td>Draft</td></tr>
              </tbody>
            </table>

            <div class="plan-box">
              <div class="side-heading">Plan summary</div>
              <div class="plan-row"><span>Workspace seats</span><span class="mono">12</span></div>
              <div class="plan-row"><span>Monthly base</span><span class="mono">$240.00</span></div>
              <div class="plan-row"><span>Tax adjustment</span><span class="mono">$0.00</span></div>
            </div>
          </div>
        </div>

        <!-- Precision Optical SVG Overlay (snapped to live DOM rects below) -->
        <svg id="optical-overlay" class="overlay-svg" viewBox="0 0 1490 874" xmlns="http://www.w3.org/2000/svg">
          <!-- Optical corner registration marks -->
          <path d="M12,56 L12,48 L20,48" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
          <path d="M1478,56 L1478,48 L1470,48" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
          <path d="M12,854 L12,862 L20,862" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
          <path d="M1478,854 L1478,862 L1470,862" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
          <g id="snap-layer"></g>
        </svg>
        <script>
        (function() {{
          const NS = "http://www.w3.org/2000/svg";
          const frame = document.querySelector(".viewport-frame").getBoundingClientRect();
          const g = document.getElementById("snap-layer");
          const el = (tag, attrs, text) => {{
            const node = document.createElementNS(NS, tag);
            for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
            if (text !== undefined) node.textContent = text;
            g.appendChild(node);
            return node;
          }};
          const box = (sel) => {{
            const r = document.querySelector(sel).getBoundingClientRect();
            return {{ x: r.left - frame.left, y: r.top - frame.top, w: r.width, h: r.height, cx: r.left - frame.left + r.width / 2, cy: r.top - frame.top + r.height / 2 }};
          }};
          const drawCursor = (x, y, color, label, dx, dy) => {{
            const grp = el("g", {{ transform: `translate(${{x.toFixed(1)}},${{y.toFixed(1)}})` }});
            const p = document.createElementNS(NS, "path");
            p.setAttribute("d", "M0,0 L0,20 L5.4,15.4 L9.2,23.2 L12.2,21.8 L8.5,14.1 L15.5,13.6 Z");
            p.setAttribute("fill", color);
            p.setAttribute("stroke", "#FFFFFF");
            p.setAttribute("stroke-width", "1.5");
            grp.appendChild(p);
            const r = document.createElementNS(NS, "rect");
            const rw = Math.max(54, label.length * 8.2 + 14);
            r.setAttribute("x", dx); r.setAttribute("y", dy); r.setAttribute("width", rw); r.setAttribute("height", 22);
            r.setAttribute("rx", 2); r.setAttribute("fill", "#FFFFFF"); r.setAttribute("stroke", color); r.setAttribute("stroke-width", "1.2");
            grp.appendChild(r);
            const t = document.createElementNS(NS, "text");
            t.setAttribute("x", dx + 7); t.setAttribute("y", dy + 15); t.setAttribute("fill", "{c['ink']}");
            t.setAttribute("font-family", "Liberation Mono, DejaVu Sans Mono, monospace");
            t.setAttribute("font-size", "11.5"); t.setAttribute("font-weight", "600");
            t.textContent = label;
            grp.appendChild(t);
          }};

          const tax = box('[data-anchor="tax-id"]');
          const inv = box('[data-anchor="inv-row"]');
          const save = box('[data-anchor="save-btn"]');
          const promo = box('[data-anchor="promo"]');

          // 1. Kerr Yield Field centered on AI-01 active lease inside Tax ID
          const kx = tax.x + tax.w * 0.56;
          const ky = tax.cy;
          el("circle", {{ cx: kx, cy: ky, r: 96, fill: "none", stroke: "{c['amber']}", "stroke-width": 1.2, "stroke-dasharray": "6,5" }});
          el("circle", {{ cx: kx, cy: ky, r: 62, fill: "none", stroke: "{c['cobalt']}", "stroke-width": 1.0, "stroke-dasharray": "2,4" }});
          el("line", {{ x1: kx, y1: ky - 96, x2: kx, y2: ky - 88, stroke: "{c['amber']}", "stroke-width": 1.2 }});
          el("line", {{ x1: kx + 96, y1: ky, x2: kx + 88, y2: ky, stroke: "{c['amber']}", "stroke-width": 1.2 }});
          el("line", {{ x1: kx, y1: ky + 96, x2: kx, y2: ky + 88, stroke: "{c['amber']}", "stroke-width": 1.2 }});
          el("line", {{ x1: kx - 96, y1: ky, x2: kx - 88, y2: ky, stroke: "{c['amber']}", "stroke-width": 1.2 }});
          // Place YIELD tag cleanly right of the ring inside open whitespace
          el("rect", {{ x: kx + 76, y: ky + 70, width: 112, height: 22, rx: 2, fill: "{c['surface']}", stroke: "{c['amber']}", "stroke-width": 1 }});
          el("text", {{ x: kx + 84, y: ky + 85, fill: "{c['amber']}", "font-family": "Liberation Mono, monospace", "font-size": 10.5, "font-weight": 600 }}, "YIELD r=96px");

          // 2. Active lease rectangle snapped tightly to Tax ID input, tag on right edge above border
          el("rect", {{ x: tax.x - 2, y: tax.y - 2, width: tax.w + 4, height: tax.h + 4, fill: "none", stroke: "{c['cobalt']}", "stroke-width": 1.6 }});
          el("rect", {{ x: tax.x + tax.w - 102, y: tax.y - 21, width: 104, height: 19, fill: "{c['cobalt']}" }});
          el("text", {{ x: tax.x + tax.w - 94, y: tax.y - 8, fill: "#FFFFFF", "font-family": "Liberation Mono, monospace", "font-size": 10, "font-weight": 600 }}, "LEASE tax-id");

          // 3. Read highlight snapped tightly to INV-4129 row, tag right-aligned above row
          el("rect", {{ x: inv.x - 2, y: inv.y - 1, width: inv.w + 4, height: inv.h + 2, fill: "none", stroke: "{c['emerald']}", "stroke-width": 1.5 }});
          el("rect", {{ x: inv.x + inv.w - 102, y: inv.y - 19, width: 104, height: 18, fill: "{c['emerald']}" }});
          el("text", {{ x: inv.x + inv.w - 95, y: inv.y - 6, fill: "#FFFFFF", "font-family": "Liberation Mono, monospace", "font-size": 9.8, "font-weight": 600 }}, "READ INV-4129");

          // 4. Gate hold outline snapped tightly to Save changes button, tag below-left cleanly clear of text
          el("rect", {{ x: save.x - 3, y: save.y - 3, width: save.w + 6, height: save.h + 6, fill: "none", stroke: "{c['amber']}", "stroke-width": 1.6, "stroke-dasharray": "4,3" }});
          el("rect", {{ x: save.x + save.w - 76, y: save.y + save.h + 5, width: 79, height: 18, fill: "{c['amber']}" }});
          el("text", {{ x: save.x + save.w - 69, y: save.y + save.h + 18, fill: "#FFFFFF", "font-family": "Liberation Mono, monospace", "font-size": 9.8, "font-weight": 600 }}, "GATE G-07");

          // 5. Trajectories with square waypoint marks
          // AI-01 into Tax ID
          el("path", {{ d: `M${{tax.x - 12}},${{tax.y - 170}} C${{tax.x + 80}},${{tax.y - 140}} ${{kx - 140}},${{ky - 44}} ${{kx}},${{ky}}`, fill: "none", stroke: "{c['cobalt']}", "stroke-width": 1.5 }});
          el("rect", {{ x: tax.x - 15, y: tax.y - 173, width: 6, height: 6, fill: "{c['cobalt']}" }});
          el("rect", {{ x: kx - 132, y: ky - 58, width: 5, height: 5, fill: "#FFFFFF", stroke: "{c['cobalt']}", "stroke-width": 1.3 }});

          // AI-02 into INV-4129 Status cell
          const c2x = inv.x + inv.w * 0.78;
          const c2y = inv.cy;
          el("path", {{ d: `M${{inv.x + inv.w - 30}},${{inv.y - 115}} C${{inv.x + inv.w - 70}},${{inv.y - 80}} ${{c2x + 30}},${{c2y - 36}} ${{c2x}},${{c2y}}`, fill: "none", stroke: "{c['emerald']}", "stroke-width": 1.5 }});
          el("rect", {{ x: inv.x + inv.w - 33, y: inv.y - 118, width: 6, height: 6, fill: "{c['emerald']}" }});
          el("rect", {{ x: c2x + 42, y: c2y - 54, width: 5, height: 5, fill: "#FFFFFF", stroke: "{c['emerald']}", "stroke-width": 1.3 }});

          // AI-03 deflected along Kerr yield boundary below Tax ID
          const c3x = promo.x + promo.w * 0.34;
          const c3y = promo.cy + 36;
          el("path", {{ d: `M${{promo.x + 38}},${{promo.y + 188}} C${{promo.x + 120}},${{promo.y + 112}} ${{kx - 140}},${{ky + 90}} ${{kx - 76}},${{ky + 72}} C${{kx - 20}},${{ky + 118}} ${{c3x - 24}},${{c3y + 10}} ${{c3x}},${{c3y}}`, fill: "none", stroke: "{c['amber']}", "stroke-width": 1.6, "stroke-dasharray": "7,4" }});
          el("rect", {{ x: promo.x + 35, y: promo.y + 185, width: 6, height: 6, fill: "{c['amber']}" }});
          el("rect", {{ x: kx - 80, y: ky + 70, width: 5, height: 5, fill: "#FFFFFF", stroke: "{c['amber']}", "stroke-width": 1.3 }});

          // AI-04 waiting at Save changes gate
          const c4x = save.x + 18;
          const c4y = save.y + save.h + 2;
          el("path", {{ d: `M${{save.x - 108}},${{save.y + 188}} C${{save.x - 62}},${{save.y + 126}} ${{c4x - 28}},${{c4y + 44}} ${{c4x}},${{c4y}}`, fill: "none", stroke: "{c['ink_muted']}", "stroke-width": 1.4 }});
          el("rect", {{ x: save.x - 111, y: save.y + 185, width: 6, height: 6, fill: "{c['ink_muted']}" }});

          // 6. Sharp cursors
          drawCursor(kx, ky, "{c['cobalt']}", "AI-01", 18, -10);
          drawCursor(c2x, c2y, "{c['emerald']}", "AI-02", 18, 12);
          drawCursor(c3x, c3y, "{c['amber']}", "AI-03", 18, 8);
          drawCursor(c4x, c4y, "{c['ink_muted']}", "AI-04", -72, 12);
        }})();
        </script>
      </div>

      <div class="canvas-footer mono">
        <span>Active frame 2.8 ms</span>
        <span style="font-family:Liberation Sans,Arial,sans-serif">Kerr yield active</span>
        <span>Viewport origin 0,0</span>
      </div>
    </section>

    <aside class="rail">
      <div class="rail-section">
        <h2>Cursors</h2>
        <div class="rail-row">
          <div class="rail-id"><span class="sq" style="background:{c['cobalt']}"></span><span class="mono">AI-01</span></div>
          <span class="state-txt">Editing</span>
        </div>
        <div class="rail-row">
          <div class="rail-id"><span class="sq" style="background:{c['emerald']}"></span><span class="mono">AI-02</span></div>
          <span class="state-txt">Inspecting</span>
        </div>
        <div class="rail-row">
          <div class="rail-id"><span class="sq" style="background:{c['amber']}"></span><span class="mono">AI-03</span></div>
          <span class="state-txt">Yielding</span>
        </div>
        <div class="rail-row">
          <div class="rail-id"><span class="sq" style="background:{c['ink_muted']}"></span><span class="mono">AI-04</span></div>
          <span class="badge-ex">Pending</span>
        </div>
      </div>

      <div class="rail-section">
        <h2>Leases</h2>
        <div class="rail-row">
          <span class="mono">tax-id</span>
          <span class="mono" style="color:{c['ink_sec']};font-size:11.5px">AI-01</span>
        </div>
        <div class="rail-row">
          <span class="mono">INV-4129</span>
          <span class="mono" style="color:{c['ink_sec']};font-size:11.5px">AI-02</span>
        </div>
        <div class="rail-row">
          <span class="mono">save-button</span>
          <span class="state-warn">Gate G-07</span>
        </div>
      </div>

      <div class="rail-section">
        <h2>Pending decision</h2>
        <div class="decision-card">
          <div class="decision-line"><span class="mono">AI-04</span> requests click on <strong>Save changes</strong> after <span class="mono">tax-id</span> updates.</div>
          <div class="decision-btns">
            <div class="btn-outline">Approve</div>
            <div class="btn-outline deny">Reject</div>
          </div>
        </div>
      </div>

      <div class="rail-section" style="margin-top:auto">
        <h2>Last event</h2>
        <div class="mono" style="font-size:11.5px;color:{c['ink_sec']};line-height:1.6">
          <div>t=14:22:08.41</div>
          <div>AI-03 deflected r=96px</div>
          <div>target tax-id locked</div>
        </div>
      </div>
    </aside>
  </main>

  <footer class="directbar">
    <div class="target-sel">
      <span>All cursors</span>
      <svg width="10" height="6" viewBox="0 0 10 6"><path d="M1,1 L5,5 L9,1" fill="none" stroke="{c['ink_sec']}" stroke-width="1.3"/></svg>
    </div>
    <div class="direct-input">Direct next step for selected cursor</div>
    <div class="btn-primary">Send</div>
  </footer>
</body>
</html>"""


def iso_pt(u: float, v: float, z: float, ox: float = 835.0, oy: float = 615.0) -> tuple[float, float]:
    """2:1 isometric projection: u right-down, v left-down, z up."""
    sx = ox + (u - v) * 0.866
    sy = oy + (u + v) * 0.42 - z
    return sx, sy


def iso_poly(u0: float, v0: float, u1: float, v1: float, z: float, fill: str, stroke: str, sw: float = 1.2, dash: str = "", opacity: float = 1.0) -> str:
    pts = [
        iso_pt(u0, v0, z),
        iso_pt(u1, v0, z),
        iso_pt(u1, v1, z),
        iso_pt(u0, v1, z),
    ]
    ps = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    op = f' fill-opacity="{opacity}"' if opacity != 1.0 else ""
    return f'<polygon points="{ps}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}{op}/>'


def iso_line(u0: float, v0: float, z0: float, u1: float, v1: float, z1: float, stroke: str, sw: float = 1.2, dash: str = "") -> str:
    x0, y0 = iso_pt(u0, v0, z0)
    x1, y1 = iso_pt(u1, v1, z1)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}"{da}/>'


def plate_02_obsidian_night() -> str:
    c = NIGHT
    z_layers = [0, 142, 284, 426]
    W, H = 480, 320

    parts: list[str] = []
    # Subtle orthogonal ground grid under PAGE
    for g in range(0, W + 1, 80):
        parts.append(iso_line(g, 0, -28, g, H, -28, "#172030", 1.0))
    for g in range(0, H + 1, 80):
        parts.append(iso_line(0, g, -28, W, g, -28, "#172030", 1.0))

    # Layer 1: PAGE
    parts.append(iso_poly(0, 0, W, H, z_layers[0], "#101724", c["hairline_strong"], 1.3))
    # Wireframe DOM boxes on PAGE
    parts.append(iso_poly(18, 18, W - 18, 60, z_layers[0], "#162033", "#2A3852", 1.0))
    parts.append(iso_poly(18, 76, 118, H - 20, z_layers[0], "#131C2D", "#25334C", 1.0))
    parts.append(iso_poly(134, 76, 330, 182, z_layers[0], "#142038", c["hairline_strong"], 1.0))
    parts.append(iso_poly(134, 198, 330, 240, z_layers[0], "#16284A", c["cobalt"], 1.2))
    parts.append(iso_poly(346, 76, W - 18, 224, z_layers[0], "#131C2D", "#25334C", 1.0))
    parts.append(iso_poly(260, 256, 330, 294, z_layers[0], "#262013", c["amber"], 1.2))

    # Corner vertical guide rails
    for (cu, cv) in [(0, 0), (W, 0), (W, H), (0, H)]:
        parts.append(iso_line(cu, cv, z_layers[0], cu, cv, z_layers[3], "#243047", 1.0, "3,5"))

    # Layer 2: PAGE TOOLS
    parts.append(iso_poly(0, 0, W, H, z_layers[1], "#121926", c["hairline_strong"], 1.3, opacity=0.88))
    # Lease & sightline geometries
    parts.append(iso_poly(126, 190, 338, 248, z_layers[1], "#162442", c["cobalt"], 1.4, opacity=0.92))
    # Sightline rays from AI-01 origin (64, 120)
    for (tu, tv, col, score) in [
        (232, 219, c["cobalt"], "0.72"),
        (398, 150, c["amber"], "0.19"),
        (295, 275, c["ink_muted"], "0.09"),
    ]:
        parts.append(iso_line(64, 120, z_layers[1], tu, tv, z_layers[1], col, 1.3, "5,3"))
        tx, ty = iso_pt(tu, tv, z_layers[1])
        parts.append(f'<rect x="{tx-3.5:.1f}" y="{ty-3.5:.1f}" width="7" height="7" fill="{col}"/>')
        parts.append(f'<text x="{tx+8:.1f}" y="{ty+4:.1f}" fill="{c["ink"]}" font-family="Liberation Mono, monospace" font-size="11" font-weight="600">{score}</text>')
    ox0, oy0 = iso_pt(64, 120, z_layers[1])
    parts.append(f'<rect x="{ox0-5:.1f}" y="{oy0-5:.1f}" width="10" height="10" fill="{c["surface"]}" stroke="{c["sky"]}" stroke-width="1.6"/>')

    # Layer 3: STREAM
    parts.append(iso_poly(0, 0, W, H, z_layers[2], "#121926", c["hairline_strong"], 1.3, opacity=0.86))
    # Timeline tracks with square event marks
    lanes = [
        (74, c["cobalt"], [(40, 120), (120, 210), (210, 325), (325, 420)]),
        (164, c["emerald"], [(60, 165), (165, 275), (275, 395)]),
        (254, c["sky"], [(85, 240), (240, 295)]),
    ]
    for lv, lcol, segs in lanes:
        parts.append(iso_line(24, lv, z_layers[2], W - 24, lv, z_layers[2], "#253046", 1.0))
        for su0, su1 in segs:
            parts.append(iso_line(su0, lv, z_layers[2], su1, lv, z_layers[2], lcol, 2.2))
            px0, py0 = iso_pt(su0, lv, z_layers[2])
            px1, py1 = iso_pt(su1, lv, z_layers[2])
            parts.append(f'<rect x="{px0-3.5:.1f}" y="{py0-3.5:.1f}" width="7" height="7" fill="{lcol}"/>')
            parts.append(f'<rect x="{px1-3.5:.1f}" y="{py1-3.5:.1f}" width="7" height="7" fill="{c["surface"]}" stroke="{lcol}" stroke-width="1.5"/>')

    # Layer 4: PAWL CATCH
    parts.append(iso_poly(0, 0, W, H, z_layers[3], "#121926", c["hairline_strong"], 1.4, opacity=0.90))
    # Gate G-07 amber zone
    parts.append(iso_poly(238, 224, 348, 300, z_layers[3], "#2C2211", c["amber"], 1.6))
    # Blocked invariant edge
    parts.append(iso_poly(356, 78, 444, 152, z_layers[3], "#2B1416", c["crimson"], 1.4, "5,3"))

    # Orthogonal drop lines linking PAGE -> PAGE TOOLS -> STREAM -> PAWL CATCH
    drop_shafts = [
        (232, 219, z_layers[0], z_layers[2], c["cobalt"]),
        (295, 275, z_layers[0], z_layers[3], c["amber"]),
        (398, 115, z_layers[1], z_layers[3], c["crimson"]),
    ]
    for du, dv, z0, z1, dcol in drop_shafts:
        parts.append(iso_line(du, dv, z0, du, dv, z1, dcol, 1.4))
        for zz in z_layers:
            if z0 <= zz <= z1:
                dx, dy = iso_pt(du, dv, zz)
                parts.append(f'<rect x="{dx-3.5:.1f}" y="{dy-3.5:.1f}" width="7" height="7" fill="{dcol}" stroke="{c["ground"]}" stroke-width="1"/>')

    # Crisp label badges placed above drop lines so shafts never strike through text
    gx, gy = iso_pt(293, 262, z_layers[3])
    parts.append(f'<rect x="{gx-22:.1f}" y="{gy-26:.1f}" width="44" height="19" rx="2" fill="#2C2211" stroke="{c["amber"]}" stroke-width="1"/>')
    parts.append(f'<text x="{gx:.1f}" y="{gy-12.5:.1f}" text-anchor="middle" fill="{c["amber"]}" font-family="Liberation Mono, monospace" font-size="11" font-weight="600">G-07</text>')
    bx, by = iso_pt(400, 115, z_layers[3])
    parts.append(f'<rect x="{bx-23:.1f}" y="{by-26:.1f}" width="46" height="19" rx="2" fill="#2B1416" stroke="{c["crimson"]}" stroke-width="1"/>')
    parts.append(f'<text x="{bx:.1f}" y="{by-12.5:.1f}" text-anchor="middle" fill="{c["crimson"]}" font-family="Liberation Mono, monospace" font-size="10.5" font-weight="600">DENY</text>')

    # Layer callout leaders on the left
    callouts = [
        (z_layers[3], "PAWL CATCH", "Approval gates and invariants", c["amber"]),
        (z_layers[2], "STREAM", "Cursor trajectories and events", c["sky"]),
        (z_layers[1], "PAGE TOOLS", "Leases and sightline rays", c["cobalt"]),
        (z_layers[0], "PAGE", "Target DOM geometry", c["ink_sec"]),
    ]
    for cz, name, desc, accent in callouts:
        lx, ly = iso_pt(0, 0, cz)
        # Left edge label anchor at x=96
        parts.append(f'<line x1="296" y1="{ly:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{c["hairline_strong"]}" stroke-width="1"/>')
        parts.append(f'<rect x="{lx-3:.1f}" y="{ly-3:.1f}" width="6" height="6" fill="{accent}"/>')
        parts.append(f'<rect x="78" y="{ly-18:.1f}" width="6" height="6" fill="{accent}"/>')
        parts.append(f'<text x="94" y="{ly-11:.1f}" fill="{c["ink"]}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">{name}</text>')
        parts.append(f'<text x="94" y="{ly+10:.1f}" fill="{c["ink_sec"]}" font-family="Liberation Sans, Arial, sans-serif" font-size="12.5">{desc}</text>')

    strata_svg = "\n".join(parts)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Swarmsight Obsidian Night 3D Strata</title>
<style>
{BASE_CSS}
body {{
  background: {c['ground']};
  color: {c['ink']};
  display: flex;
  flex-direction: column;
}}
.topbar {{
  height: 54px;
  background: {c['surface']};
  border-bottom: 1px solid {c['hairline']};
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  padding: 0 24px;
  flex-shrink: 0;
}}
.brand {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 15px;
  font-weight: 600;
}}
.segmented {{
  display: inline-flex;
  border: 1px solid {c['hairline']};
  border-radius: 3px;
  background: {c['ground']};
  overflow: hidden;
}}
.seg {{
  height: 32px;
  padding: 0 18px;
  display: flex;
  align-items: center;
  font-size: 13px;
  font-weight: 500;
  color: {c['ink_sec']};
  border-right: 1px solid {c['hairline']};
}}
.seg:last-child {{ border-right: none; }}
.seg.active {{
  background: {c['cobalt']};
  color: {c['ink']};
}}
.topbar-right {{
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 16px;
  font-size: 12px;
  color: {c['ink_muted']};
}}
.workspace {{
  flex: 1;
  display: flex;
  min-height: 0;
}}
.stage {{
  flex: 1;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}}
.rail {{
  width: 320px;
  background: {c['surface']};
  border-left: 1px solid {c['hairline']};
  padding: 26px 24px;
  display: flex;
  flex-direction: column;
  gap: 28px;
}}
.rail h2 {{
  font-size: 13px;
  font-weight: 600;
  color: {c['ink']};
  margin-bottom: 12px;
}}
.aperture-grid {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
}}
.ap-btn {{
  height: 38px;
  border: 1px solid {c['hairline_strong']};
  background: {c['ground']};
  color: {c['ink_sec']};
  border-radius: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 600;
}}
.ap-btn.active {{
  border-color: {c['cobalt']};
  background: {c['cobalt_soft']};
  color: {c['ink']};
}}
.finish-row {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border: 1px solid {c['hairline_strong']};
  border-radius: 2px;
  overflow: hidden;
}}
.fin-btn {{
  height: 34px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12.5px;
  color: {c['ink_sec']};
  background: {c['ground']};
  border-right: 1px solid {c['hairline_strong']};
}}
.fin-btn:last-child {{ border-right: none; }}
.fin-btn.active {{
  background: {c['surface_alt']};
  color: {c['ink']};
  font-weight: 600;
}}
.layer-row {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid {c['hairline']};
  font-size: 12.5px;
}}
.layer-row:last-child {{ border-bottom: none; }}
.chk {{
  width: 14px;
  height: 14px;
  border: 1.5px solid {c['sky']};
  display: inline-flex;
  align-items: center;
  justify-content: center;
}}
.chk-in {{
  width: 8px;
  height: 8px;
  background: {c['sky']};
}}
.kv {{
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid {c['hairline']};
  font-size: 12.5px;
}}
.kv:last-child {{ border-bottom: none; }}
.kv span:first-child {{ color: {c['ink_muted']}; }}
.legend {{
  height: 48px;
  background: {c['surface']};
  border-top: 1px solid {c['hairline']};
  padding: 0 28px;
  display: flex;
  align-items: center;
  gap: 32px;
  font-size: 12px;
  color: {c['ink_sec']};
}}
.leg-item {{
  display: flex;
  align-items: center;
  gap: 9px;
}}
.swatch {{
  width: 18px;
  height: 3px;
  display: inline-block;
}}
</style>
</head>
<body>
  <header class="topbar">
    <div class="brand">
      <svg width="20" height="20" viewBox="0 0 20 20">
        <rect x="2" y="2" width="16" height="16" fill="none" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="10" y1="0" x2="10" y2="5" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="10" y1="15" x2="10" y2="20" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="0" y1="10" x2="5" y2="10" stroke="{c['ink']}" stroke-width="1.5"/>
        <line x1="15" y1="10" x2="20" y2="10" stroke="{c['ink']}" stroke-width="1.5"/>
        <rect x="8" y="8" width="4" height="4" fill="{c['cobalt']}"/>
      </svg>
      <span>Swarmsight</span>
    </div>
    <nav class="segmented">
      <div class="seg">Viewport</div>
      <div class="seg">2D Map</div>
      <div class="seg active">3D Strata</div>
    </nav>
    <div class="topbar-right">
      <span>Night polarity</span>
      <span class="mono">room:billing-audit</span>
    </div>
  </header>

  <main class="workspace">
    <section class="stage">
      <svg width="1600" height="978" viewBox="0 0 1600 978" xmlns="http://www.w3.org/2000/svg">
        <!-- Subtle frame registration marks -->
        <path d="M28,44 L28,28 L44,28" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
        <path d="M1572,44 L1572,28 L1556,28" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
        <path d="M28,934 L28,950 L44,950" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
        <path d="M1572,934 L1572,950 L1556,950" fill="none" stroke="{c['hairline_strong']}" stroke-width="1"/>
        <text x="54" y="54" fill="{c['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11.5">projection 2:1 isometric</text>
        <text x="1420" y="54" fill="{c['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11.5">z-gap 142px</text>
        {strata_svg}
      </svg>
    </section>

    <aside class="rail">
      <div>
        <h2>Aperture</h2>
        <div class="aperture-grid mono">
          <div class="ap-btn">0</div>
          <div class="ap-btn">1</div>
          <div class="ap-btn active">2</div>
          <div class="ap-btn">3</div>
        </div>
        <div style="margin-top:12px">
          <svg width="272" height="24" viewBox="0 0 272 24">
            <rect x="0" y="2" width="272" height="2" fill="{c['amber']}"/>
            <rect x="0" y="8" width="272" height="2" fill="{c['sky']}"/>
            <rect x="0" y="14" width="272" height="2" fill="{c['cobalt']}"/>
            <rect x="0" y="20" width="272" height="2" fill="{c['hairline_strong']}"/>
          </svg>
        </div>
      </div>

      <div>
        <h2>Finish</h2>
        <div class="finish-row">
          <div class="fin-btn active">Line</div>
          <div class="fin-btn">Glass</div>
          <div class="fin-btn">Optic</div>
        </div>
      </div>

      <div>
        <h2>Layers</h2>
        <div class="layer-row">
          <span class="mono">PAWL CATCH</span>
          <span class="chk"><span class="chk-in" style="background:{c['amber']}"></span></span>
        </div>
        <div class="layer-row">
          <span class="mono">STREAM</span>
          <span class="chk"><span class="chk-in" style="background:{c['sky']}"></span></span>
        </div>
        <div class="layer-row">
          <span class="mono">PAGE TOOLS</span>
          <span class="chk"><span class="chk-in" style="background:{c['cobalt']}"></span></span>
        </div>
        <div class="layer-row">
          <span class="mono">PAGE</span>
          <span class="chk"><span class="chk-in" style="background:{c['ink_sec']}"></span></span>
        </div>
      </div>

      <div>
        <h2>Selected node</h2>
        <div class="kv"><span>Identifier</span><span class="mono">G-07</span></div>
        <div class="kv"><span>Status</span><span style="color:{c['amber']};font-weight:600">Hold</span></div>
        <div class="kv"><span>Target</span><span class="mono">save-button</span></div>
        <div class="kv"><span>Waiting</span><span class="mono">AI-04</span></div>
        <div class="kv"><span>Plane</span><span class="mono">PAWL CATCH</span></div>
      </div>

      <div style="margin-top:auto">
        <h2>Render budget</h2>
        <div class="kv"><span>Frame time</span><span class="mono">3.1 ms</span></div>
        <div class="kv"><span>Loop</span><span class="mono">single rAF</span></div>
      </div>
    </aside>
  </main>

  <footer class="legend">
    <div class="leg-item"><span class="swatch" style="background:{c['cobalt']}"></span><span>Active lease path</span></div>
    <div class="leg-item"><span class="swatch" style="background:{c['emerald']}"></span><span>Read-only inspection</span></div>
    <div class="leg-item"><span class="swatch" style="background:{c['sky']}"></span><span>Sightline ray</span></div>
    <div class="leg-item"><span class="swatch" style="background:{c['amber']}"></span><span>Gate hold</span></div>
    <div class="leg-item"><span class="swatch" style="background:{c['crimson']}"></span><span>Blocked edge</span></div>
  </footer>
</body>
</html>"""


def kerr_streamlines_svg() -> str:
    """Compute real tangential Kerr-like yield-field streamlines around (440, 290)."""
    cx, cy = 440.0, 286.0
    r_core = 54.0
    r_yield = 112.0
    spin = 0.65
    lines: list[str] = []

    # Background coordinate grid
    for gx in range(60, 900, 40):
        lines.append(f'<line x1="{gx}" y1="90" x2="{gx}" y2="480" stroke="#182235" stroke-width="1"/>')
    for gy in range(100, 490, 40):
        lines.append(f'<line x1="60" y1="{gy}" x2="880" y2="{gy}" stroke="#182235" stroke-width="1"/>')

    # Integrate streamlines using RK2 over a dipole + tangential frame-dragging field
    starts_y = [-168, -138, -108, -80, -54, -28, -8, 12, 34, 60, 88, 118, 148, 174]
    for sy0 in starts_y:
        x = 68.0
        y = cy + sy0
        pts = [(x, y)]
        dt = 6.0
        for _ in range(155):
            def vel(px: float, py: float) -> tuple[float, float]:
                dx = px - cx
                dy = py - cy
                r2 = dx * dx + dy * dy
                r = math.sqrt(max(r2, 1.0))
                if r < r_core + 4.0:
                    return 0.0, 0.0
                # Potential flow around cylinder + Kerr frame-drag swirl
                a2 = (r_core + 10.0) ** 2
                ux = 1.0 - a2 * (dx * dx - dy * dy) / (r2 * r2)
                uy = -a2 * (2.0 * dx * dy) / (r2 * r2)
                swirl = spin * (r_core * 1.15) / (r + 18.0)
                ux += -swirl * (dy / r)
                uy += swirl * (dx / r)
                mag = math.hypot(ux, uy)
                if mag < 1e-4:
                    return 1.0, 0.0
                return ux / mag, uy / mag

            vx1, vy1 = vel(x, y)
            if vx1 == 0.0 and vy1 == 0.0:
                break
            vx2, vy2 = vel(x + 0.5 * dt * vx1, y + 0.5 * dt * vy1)
            x += dt * vx2
            y += dt * vy2
            if x > 872.0 or y < 86.0 or y > 486.0:
                break
            pts.append((x, y))

        if len(pts) < 4:
            continue
        is_primary = abs(sy0) <= 60
        col = "#F59E0B" if sy0 in (-28, -8, 12) else ("#2E74FF" if is_primary else "#3A4E70")
        sw = "1.7" if sy0 in (-28, -8, 12) else ("1.25" if is_primary else "1.0")
        d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        lines.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        # Square sample marks along deflected streamlines
        if sy0 in (-28, 12, -108, 118):
            for idx in (28, 62, 98):
                if idx < len(pts):
                    mx, my = pts[idx]
                    lines.append(f'<rect x="{mx-2.5:.1f}" y="{my-2.5:.1f}" width="5" height="5" fill="{col}"/>')

    # Exclusion core and yield ring
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{r_yield}" fill="none" stroke="#F59E0B" stroke-width="1.4" stroke-dasharray="6,5"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{r_core}" fill="#0B1018" stroke="#2E74FF" stroke-width="2"/>')
    # Crosshair inside core
    lines.append(f'<line x1="{cx-10}" y1="{cy}" x2="{cx+10}" y2="{cy}" stroke="#7AA2FF" stroke-width="1.2"/>')
    lines.append(f'<line x1="{cx}" y1="{cy-10}" x2="{cx}" y2="{cy+10}" stroke="#7AA2FF" stroke-width="1.2"/>')
    lines.append(f'<text x="{cx-18}" y="{cy+26}" fill="#E8EEF7" font-family="Liberation Mono, monospace" font-size="11" font-weight="600">AI-01</text>')
    lines.append(f'<rect x="{cx+r_yield+6:.1f}" y="{cy-95:.1f}" width="108" height="19" rx="2" fill="#0B1018" stroke="#F59E0B" stroke-width="0.9"/>')
    lines.append(f'<text x="{cx+r_yield+12:.1f}" y="{cy-82:.1f}" fill="#F59E0B" font-family="Liberation Mono, monospace" font-size="10.5" font-weight="600">r_yield = 112px</text>')
    lines.append(f'<rect x="{cx+r_core+10:.1f}" y="{cy-39:.1f}" width="96" height="18" rx="2" fill="#0B1018" stroke="#7AA2FF" stroke-width="0.8"/>')
    lines.append(f'<text x="{cx+r_core+16:.1f}" y="{cy-26:.1f}" fill="#7AA2FF" font-family="Liberation Mono, monospace" font-size="10.5">r_core = 54px</text>')
    # Spin arrow around core
    lines.append(f'<path d="M{cx-28:.1f},{cy-48:.1f} A56,56 0 0,1 {cx+28:.1f},{cy-48:.1f}" fill="none" stroke="#7AA2FF" stroke-width="1.5"/>')
    lines.append(f'<polygon points="{cx+28:.1f},{cy-48:.1f} {cx+20:.1f},{cy-53:.1f} {cx+22:.1f},{cy-43:.1f}" fill="#7AA2FF"/>')
    return "\n".join(lines)


def plate_03_cursor_physics() -> str:
    d = DAY
    n = NIGHT
    kerr_svg = kerr_streamlines_svg()
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Cursor Physics and Yield Field</title>
<style>
{BASE_CSS}
body {{
  width: 1920px;
  height: 1080px;
  display: grid;
  grid-template-columns: 960px 960px;
  grid-template-rows: 540px 540px;
}}
.quad {{
  position: relative;
  overflow: hidden;
  padding: 28px 34px;
}}
.day {{
  background: {d['ground']};
  color: {d['ink']};
}}
.night {{
  background: {n['ground']};
  color: {n['ink']};
}}
.q-head {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 14px;
}}
.q-title {{
  font-size: 18px;
  font-weight: 600;
  letter-spacing: -0.015em;
}}
.q-meta {{
  font-size: 11.5px;
}}
.tl {{ border-right: 1px solid #33415C; border-bottom: 1px solid #33415C; }}
.tr {{ border-bottom: 1px solid #33415C; }}
.bl {{ border-right: 1px solid #33415C; }}
</style>
</head>
<body>
  <!-- Q1: Focus Lens (Daylight) -->
  <section class="quad day tl">
    <div class="q-head">
      <div class="q-title">Focus lens</div>
      <div class="q-meta mono" style="color:{d['ink_muted']}">scale 1.00 to 1.04   140 ms ease-out</div>
    </div>
    <svg width="892" height="442" viewBox="0 0 892 442" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="892" height="442" fill="{d['surface']}" stroke="{d['hairline']}" stroke-width="1"/>
      <!-- Precision background grid -->
      <line x1="446" y1="0" x2="446" y2="442" stroke="{d['hairline']}" stroke-width="1"/>
      <!-- Left: Target UI + concentric distance ticks -->
      <circle cx="222" cy="212" r="144" fill="none" stroke="{d['hairline']}" stroke-width="1" stroke-dasharray="3,4"/>
      <circle cx="222" cy="212" r="96" fill="none" stroke="{d['hairline_strong']}" stroke-width="1"/>
      <circle cx="222" cy="212" r="52" fill="none" stroke="{d['cobalt']}" stroke-width="1.3"/>
      <rect x="132" y="186" width="180" height="52" fill="{d['cobalt_soft']}" stroke="{d['cobalt']}" stroke-width="1.5"/>
      <text x="174" y="217" fill="{d['ink']}" font-family="Liberation Sans, Arial, sans-serif" font-size="14" font-weight="600">Confirm order</text>
      <!-- Corner focus brackets -->
      <path d="M122,192 L122,176 L138,176" fill="none" stroke="{d['ink']}" stroke-width="1.6"/>
      <path d="M322,192 L322,176 L306,176" fill="none" stroke="{d['ink']}" stroke-width="1.6"/>
      <path d="M122,232 L122,248 L138,248" fill="none" stroke="{d['ink']}" stroke-width="1.6"/>
      <path d="M322,232 L322,248 L306,248" fill="none" stroke="{d['ink']}" stroke-width="1.6"/>
      <!-- Distance ticks with clean opaque backing -->
      <rect x="200" y="64" width="46" height="16" fill="{d['surface']}"/>
      <text x="223" y="76" text-anchor="middle" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10.5">d=48px</text>
      <rect x="200" y="112" width="46" height="16" fill="{d['surface']}"/>
      <text x="223" y="124" text-anchor="middle" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10.5">d=24px</text>
      <rect x="200" y="154" width="46" height="16" fill="{d['surface']}"/>
      <text x="223" y="166" text-anchor="middle" fill="{d['cobalt']}" font-family="Liberation Mono, monospace" font-size="10.5">d=12px</text>
      <!-- Cursor snapped cleanly to lower-right corner of button -->
      <path d="M292,226 L292,246 L297.4,241.4 L301.2,249.2 L304.2,247.8 L300.5,240.1 L307.5,239.6 Z"
            fill="{d['cobalt']}" stroke="#FFFFFF" stroke-width="1.5"/>
      <text x="24" y="420" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11">target bounds snapped to 1px device grid</text>

      <!-- Right: Spring-damped step response chart (straight segments, square marks) -->
      <text x="480" y="44" fill="{d['ink']}" font-family="Liberation Sans, Arial, sans-serif" font-size="13" font-weight="600">Response profile</text>
      <line x1="496" y1="308" x2="852" y2="308" stroke="{d['ink']}" stroke-width="1.2"/>
      <line x1="496" y1="90" x2="496" y2="308" stroke="{d['ink']}" stroke-width="1.2"/>
      <!-- Reference settle line -->
      <line x1="496" y1="158" x2="852" y2="158" stroke="{d['hairline_strong']}" stroke-width="1" stroke-dasharray="4,4"/>
      <text x="462" y="162" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10">1.04</text>
      <text x="462" y="311" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10">1.00</text>
      <!-- Response curve with straight lines and square marks -->
      <polyline points="496,308 548,224 600,152 652,148 704,158 764,158 836,158"
                fill="none" stroke="{d['cobalt']}" stroke-width="2"/>
      <rect x="493" y="305" width="6" height="6" fill="{d['cobalt']}"/>
      <rect x="545" y="221" width="6" height="6" fill="{d['cobalt']}"/>
      <rect x="597" y="149" width="6" height="6" fill="{d['cobalt']}"/>
      <rect x="649" y="145" width="6" height="6" fill="{d['cobalt']}"/>
      <rect x="701" y="155" width="6" height="6" fill="{d['cobalt']}"/>
      <rect x="833" y="155" width="6" height="6" fill="{d['cobalt']}"/>
      <!-- Axis ticks -->
      <text x="488" y="330" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10.5">0 ms</text>
      <text x="585" y="330" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10.5">60 ms</text>
      <text x="684" y="330" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10.5">140 ms</text>
      <text x="802" y="330" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="10.5">settled</text>
      <!-- Overshoot callout -->
      <line x1="652" y1="120" x2="652" y2="145" stroke="{d['amber']}" stroke-width="1"/>
      <text x="620" y="114" fill="{d['amber']}" font-family="Liberation Mono, monospace" font-size="10.5">max 0.6% overshoot</text>
      <text x="480" y="400" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11">reduced-motion: instant 0 ms state snap</text>
      <text x="480" y="420" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11">gpu properties only: transform, opacity</text>
    </svg>
  </section>

  <!-- Q2: Kerr Yield Field (Obsidian) -->
  <section class="quad night tr">
    <div class="q-head">
      <div class="q-title">Kerr yield field</div>
      <div class="q-meta mono" style="color:{n['ink_muted']}">spin a=0.65   min_sep 28px   dt &lt;= 16.6 ms</div>
    </div>
    <svg width="892" height="442" viewBox="48 64 850 436" xmlns="http://www.w3.org/2000/svg">
      <rect x="48" y="64" width="850" height="436" fill="{n['surface']}" stroke="{n['hairline']}" stroke-width="1"/>
      {kerr_svg}
      <text x="68" y="482" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11">tangential deflection prevents head-on collision and lease stall</text>
    </svg>
  </section>

  <!-- Q3: Mitosis Split SEAL A / SEAL B (Obsidian) -->
  <section class="quad night bl">
    <div class="q-head">
      <div class="q-title">Mitosis split</div>
      <div class="q-meta" style="color:{n['ink_muted']}">single lease cell to isolated sibling branches</div>
    </div>
    <svg width="892" height="442" viewBox="0 0 892 442" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="892" height="442" fill="{n['surface']}" stroke="{n['hairline']}" stroke-width="1"/>
      <!-- Vertical stage columns -->
      <line x1="224" y1="24" x2="224" y2="386" stroke="{n['hairline']}" stroke-width="1" stroke-dasharray="3,5"/>
      <line x1="448" y1="24" x2="448" y2="386" stroke="{n['hairline']}" stroke-width="1" stroke-dasharray="3,5"/>
      <line x1="672" y1="24" x2="672" y2="386" stroke="{n['hairline']}" stroke-width="1" stroke-dasharray="3,5"/>

      <!-- Stage 1: Parent AI-01 -->
      <rect x="64" y="160" width="110" height="92" fill="{n['cobalt_soft']}" stroke="{n['cobalt']}" stroke-width="1.6"/>
      <rect x="64" y="160" width="60" height="20" fill="{n['cobalt']}"/>
      <text x="72" y="174" fill="#FFFFFF" font-family="Liberation Mono, monospace" font-size="10.5" font-weight="600">AI-01</text>
      <text x="82" y="216" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="11.5">lease-root</text>

      <!-- Stage 2: Waist pinch -->
      <path d="M270,136 L402,136 L402,190 L374,206 L402,222 L402,276 L270,276 L270,222 L298,206 L270,190 Z"
            fill="{n['surface_alt']}" stroke="{n['sky']}" stroke-width="1.5"/>
      <line x1="298" y1="206" x2="374" y2="206" stroke="{n['amber']}" stroke-width="1.4" stroke-dasharray="4,3"/>
      <text x="302" y="198" fill="{n['amber']}" font-family="Liberation Mono, monospace" font-size="10">partition</text>

      <!-- Stage 3: Branch separation -->
      <rect x="496" y="102" width="128" height="78" fill="{n['cobalt_soft']}" stroke="{n['cobalt']}" stroke-width="1.6"/>
      <rect x="496" y="232" width="128" height="78" fill="{n['emerald_soft']}" stroke="{n['emerald']}" stroke-width="1.6"/>
      <line x1="560" y1="180" x2="560" y2="232" stroke="{n['ink_muted']}" stroke-width="1.2"/>
      <rect x="556" y="202" width="8" height="8" fill="{n['ground']}" stroke="{n['ink_muted']}" stroke-width="1.2"/>
      <text x="514" y="146" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="11.5">SEAL A</text>
      <text x="514" y="276" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="11.5">SEAL B</text>

      <!-- Stage 4: Settled sealed siblings -->
      <rect x="708" y="84" width="144" height="86" fill="{n['cobalt_soft']}" stroke="{n['cobalt']}" stroke-width="1.8"/>
      <rect x="708" y="84" width="76" height="20" fill="{n['cobalt']}"/>
      <text x="716" y="98" fill="#FFFFFF" font-family="Liberation Mono, monospace" font-size="10.5" font-weight="600">SEAL A</text>
      <text x="720" y="136" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="11">read-only</text>
      <text x="720" y="155" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10.5">lease-a</text>

      <rect x="708" y="242" width="144" height="86" fill="{n['emerald_soft']}" stroke="{n['emerald']}" stroke-width="1.8"/>
      <rect x="708" y="242" width="76" height="20" fill="{n['emerald']}"/>
      <text x="716" y="256" fill="#0B1018" font-family="Liberation Mono, monospace" font-size="10.5" font-weight="600">SEAL B</text>
      <text x="720" y="294" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="11">write scope</text>
      <text x="720" y="313" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10.5">lease-b</text>

      <!-- Zero-overlap invariant brace -->
      <line x1="780" y1="170" x2="780" y2="242" stroke="{n['ink_sec']}" stroke-width="1.2"/>
      <line x1="772" y1="170" x2="788" y2="170" stroke="{n['ink_sec']}" stroke-width="1.2"/>
      <line x1="772" y1="242" x2="788" y2="242" stroke="{n['ink_sec']}" stroke-width="1.2"/>
      <text x="794" y="210" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10.5">gap &gt;= 72px</text>

      <!-- Bottom timeline bar -->
      <line x1="64" y1="398" x2="852" y2="398" stroke="{n['hairline_strong']}" stroke-width="1.3"/>
      <rect x="115" y="394" width="8" height="8" fill="{n['cobalt']}"/>
      <rect x="332" y="394" width="8" height="8" fill="{n['sky']}"/>
      <rect x="556" y="394" width="8" height="8" fill="{n['emerald']}"/>
      <rect x="776" y="394" width="8" height="8" fill="{n['ink']}"/>
      <text x="98" y="422" fill="{n['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11">t = 0 ms</text>
      <text x="308" y="422" fill="{n['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11">t = 120 ms</text>
      <text x="532" y="422" fill="{n['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11">t = 260 ms</text>
      <text x="756" y="422" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="11">settled</text>
    </svg>
  </section>

  <!-- Q4: Parcel Sightlines 0.72 / 0.19 / 0.09 (Daylight) -->
  <section class="quad day">
    <div class="q-head">
      <div class="q-title">Parcel sightlines</div>
      <div class="q-meta" style="color:{d['ink_muted']}">deterministic occlusion weights</div>
    </div>
    <svg width="892" height="442" viewBox="0 0 892 442" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="892" height="442" fill="{d['surface']}" stroke="{d['hairline']}" stroke-width="1"/>
      <line x1="510" y1="0" x2="510" y2="442" stroke="{d['hairline']}" stroke-width="1"/>

      <!-- Left: Top-down optical ray diagram -->
      <!-- Origin -->
      <rect x="58" y="210" width="16" height="16" fill="{d['ink']}"/>
      <text x="42" y="246" fill="{d['ink']}" font-family="Liberation Mono, monospace" font-size="11" font-weight="600">ORIGIN</text>

      <!-- Candidate parcels -->
      <!-- Primary 0.72 -->
      <rect x="364" y="64" width="114" height="72" fill="{d['cobalt_soft']}" stroke="{d['cobalt']}" stroke-width="1.6"/>
      <text x="378" y="96" fill="{d['ink']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">parcel-a</text>
      <text x="378" y="116" fill="{d['cobalt']}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">0.72</text>

      <!-- Secondary 0.19 -->
      <rect x="364" y="182" width="114" height="72" fill="{d['amber_soft']}" stroke="{d['amber']}" stroke-width="1.5"/>
      <text x="378" y="214" fill="{d['ink']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">parcel-b</text>
      <text x="378" y="234" fill="{d['amber']}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">0.19</text>

      <!-- Occluded 0.09 -->
      <rect x="364" y="300" width="114" height="72" fill="{d['surface_alt']}" stroke="{d['ink_muted']}" stroke-width="1.3"/>
      <text x="378" y="332" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">parcel-c</text>
      <text x="378" y="352" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">0.09</text>

      <!-- Blocker rectangles -->
      <rect x="218" y="192" width="54" height="24" fill="{d['ground']}" stroke="{d['ink']}" stroke-width="1.2"/>
      <text x="224" y="184" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="9.5">popover</text>

      <rect x="196" y="256" width="112" height="66" fill="{d['ground']}" stroke="{d['ink']}" stroke-width="1.2"/>
      <text x="206" y="294" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10.5">modal</text>

      <!-- Rays -->
      <line x1="74" y1="218" x2="364" y2="100" stroke="{d['cobalt']}" stroke-width="2"/>
      <line x1="74" y1="218" x2="364" y2="218" stroke="{d['amber']}" stroke-width="1.6" stroke-dasharray="6,4"/>
      <line x1="74" y1="218" x2="364" y2="336" stroke="{d['ink_muted']}" stroke-width="1.4" stroke-dasharray="3,4"/>
      <!-- Intersection marks -->
      <rect x="214" y="214" width="8" height="8" fill="{d['amber']}"/>
      <rect x="192" y="262" width="8" height="8" fill="{d['crimson']}"/>
      <text x="24" y="420" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11">pkg/psy_domain/parcel_sightlines.blood</text>

      <!-- Right: Straight-line score bars with square terminal marks -->
      <text x="542" y="52" fill="{d['ink']}" font-family="Liberation Sans, Arial, sans-serif" font-size="13.5" font-weight="600">Visibility weights</text>

      <text x="542" y="114" fill="{d['ink']}" font-family="Liberation Mono, monospace" font-size="12">parcel-a</text>
      <text x="822" y="114" fill="{d['cobalt']}" font-family="Liberation Mono, monospace" font-size="12.5" font-weight="600">0.72</text>
      <line x1="542" y1="132" x2="854" y2="132" stroke="{d['hairline']}" stroke-width="4"/>
      <line x1="542" y1="132" x2="766" y2="132" stroke="{d['cobalt']}" stroke-width="4"/>
      <rect x="762" y="128" width="8" height="8" fill="{d['cobalt']}"/>
      <text x="542" y="156" fill="{d['ink_sec']}" font-family="Liberation Sans, Arial, sans-serif" font-size="12">Unobstructed line of sight</text>

      <text x="542" y="212" fill="{d['ink']}" font-family="Liberation Mono, monospace" font-size="12">parcel-b</text>
      <text x="822" y="212" fill="{d['amber']}" font-family="Liberation Mono, monospace" font-size="12.5" font-weight="600">0.19</text>
      <line x1="542" y1="230" x2="854" y2="230" stroke="{d['hairline']}" stroke-width="4"/>
      <line x1="542" y1="230" x2="601" y2="230" stroke="{d['amber']}" stroke-width="4"/>
      <rect x="597" y="226" width="8" height="8" fill="{d['amber']}"/>
      <text x="542" y="254" fill="{d['ink_sec']}" font-family="Liberation Sans, Arial, sans-serif" font-size="12">Clipped by transient popover</text>

      <text x="542" y="310" fill="{d['ink']}" font-family="Liberation Mono, monospace" font-size="12">parcel-c</text>
      <text x="822" y="310" fill="{d['ink_muted']}" font-family="Liberation Mono, monospace" font-size="12.5" font-weight="600">0.09</text>
      <line x1="542" y1="328" x2="854" y2="328" stroke="{d['hairline']}" stroke-width="4"/>
      <line x1="542" y1="328" x2="570" y2="328" stroke="{d['ink_muted']}" stroke-width="4"/>
      <rect x="566" y="324" width="8" height="8" fill="{d['ink_muted']}"/>
      <text x="542" y="352" fill="{d['ink_sec']}" font-family="Liberation Sans, Arial, sans-serif" font-size="12">Blocked behind active modal</text>

      <text x="542" y="420" fill="{d['ink_sec']}" font-family="Liberation Mono, monospace" font-size="11">sum = 1.00   pure function (caps: [])</text>
    </svg>
  </section>
</body>
</html>"""


def plate_04_capability_architecture() -> str:
    n = NIGHT
    cx, cy = 735.0, 540.0

    # Ring 2: 6 ACP agent provider nodes
    providers = [
        ("agy", "ACP stdio", -148),
        ("opencode", "ACP stdio", -90),
        ("grok", "ACP stdio", -32),
        ("copilot", "ACP stdio", 32),
        ("claude", "stream-json", 90),
        ("codex", "app-server", 148),
    ]
    r_sdk = 310.0
    prov_nodes: list[str] = []
    for name, mode, deg in providers:
        rad = math.radians(deg)
        px = cx + r_sdk * math.cos(rad)
        py = cy + r_sdk * math.sin(rad)
        # Radial connector to Ring 1
        ix = cx + 215.0 * math.cos(rad)
        iy = cy + 215.0 * math.sin(rad)
        prov_nodes.append(f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{n["sky"]}" stroke-width="1.2"/>')
        prov_nodes.append(f'<rect x="{px-56:.1f}" y="{py-22:.1f}" width="112" height="44" rx="2" fill="{n["surface_alt"]}" stroke="{n["sky"]}" stroke-width="1.4"/>')
        prov_nodes.append(f'<text x="{px:.1f}" y="{py-2:.1f}" text-anchor="middle" fill="{n["ink"]}" font-family="Liberation Mono, monospace" font-size="12.5" font-weight="600">{name}</text>')
        prov_nodes.append(f'<text x="{px:.1f}" y="{py+14:.1f}" text-anchor="middle" fill="{n["ink_sec"]}" font-family="Liberation Mono, monospace" font-size="10">{mode}</text>')

    # Ring 3: External adapters placed cleanly on outer circle (radius 442)
    adapters = [
        ("blood-browser", "0.1.1  CDP", -154),
        ("blooddb", "0.7.0  CLI", -114),
        ("argos", "MIT  bwl", -66),
        ("blood-computer-use", "MIT  ObjC", -24),
        ("blade", "Apache-2.0", 24),
        ("dracula", "MIT  SQLite", 66),
        ("blood-mcp", "MIT  v0.3.0", 114),
        ("acp-blood", "MIT  507bb6e", 154),
    ]
    r_ext = 448.0
    ext_nodes: list[str] = []
    for name, sub, deg in adapters:
        rad = math.radians(deg)
        px = cx + r_ext * math.cos(rad)
        py = cy + r_ext * math.sin(rad)
        w = max(142.0, len(name) * 8.4 + 28.0)
        # Dashed connector to Ring 2
        ix = cx + 318.0 * math.cos(rad)
        iy = cy + 318.0 * math.sin(rad)
        ext_nodes.append(f'<line x1="{ix:.1f}" y1="{iy:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{n["amber"]}" stroke-width="1" stroke-dasharray="4,4"/>')
        ext_nodes.append(f'<rect x="{px-w/2:.1f}" y="{py-22:.1f}" width="{w:.1f}" height="44" rx="2" fill="{n["surface"]}" stroke="{n["amber"]}" stroke-width="1.3" stroke-dasharray="5,3"/>')
        ext_nodes.append(f'<text x="{px:.1f}" y="{py-2:.1f}" text-anchor="middle" fill="{n["ink"]}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">{name}</text>')
        ext_nodes.append(f'<text x="{px:.1f}" y="{py+14:.1f}" text-anchor="middle" fill="{n["amber"]}" font-family="Liberation Mono, monospace" font-size="9.5">{sub}</text>')

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Blood-Orgy Capability Architecture</title>
<style>
{BASE_CSS}
body {{
  background: {n['ground']};
  color: {n['ink']};
  display: grid;
  grid-template-columns: 1470px 450px;
}}
.diagram {{
  position: relative;
  border-right: 1px solid {n['hairline']};
}}
.sidebar {{
  background: {n['surface']};
  padding: 40px 34px;
  display: flex;
  flex-direction: column;
  gap: 32px;
}}
h1 {{
  font-size: 26px;
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.2;
}}
.sub {{
  margin-top: 8px;
  font-size: 13px;
  color: {n['ink_sec']};
}}
h2 {{
  font-size: 13px;
  font-weight: 600;
  color: {n['ink']};
  margin-bottom: 12px;
}}
.tbl {{
  width: 100%;
  border-collapse: collapse;
  font-size: 12.5px;
}}
.tbl td {{
  padding: 10px 0;
  border-bottom: 1px solid {n['hairline']};
}}
.tbl td:first-child {{ color: {n['ink_sec']}; }}
.tbl td:last-child {{ text-align: right; font-weight: 600; color: {n['ink']}; }}
.leg {{
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 0;
  font-size: 12.5px;
  color: {n['ink_sec']};
}}
.ring-chip {{
  width: 24px;
  height: 12px;
  display: inline-block;
  flex-shrink: 0;
}}
.policy-box {{
  border-top: 1px solid {n['hairline_strong']};
  padding-top: 16px;
  font-size: 12.5px;
  line-height: 1.55;
  color: {n['ink_sec']};
}}
</style>
</head>
<body>
  <section class="diagram">
    <svg width="1470" height="1080" viewBox="0 0 1470 1080" xmlns="http://www.w3.org/2000/svg">
      <!-- Subtle blueprint crosshairs -->
      <line x1="0" y1="{cy}" x2="1470" y2="{cy}" stroke="#162030" stroke-width="1"/>
      <line x1="{cx}" y1="0" x2="{cx}" y2="1080" stroke="#162030" stroke-width="1"/>
      <!-- Corner registration marks -->
      <path d="M28,46 L28,28 L46,28" fill="none" stroke="{n['hairline_strong']}" stroke-width="1"/>
      <path d="M1442,46 L1442,28 L1424,28" fill="none" stroke="{n['hairline_strong']}" stroke-width="1"/>
      <path d="M28,1034 L28,1052 L46,1052" fill="none" stroke="{n['hairline_strong']}" stroke-width="1"/>
      <path d="M1442,1034 L1442,1052 L1424,1052" fill="none" stroke="{n['hairline_strong']}" stroke-width="1"/>

      <!-- Outer boundary label -->
      <text x="48" y="54" fill="{n['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11.5">PROCESS BOUNDARY: core binary strictly &lt; 8 MiB (inside Ring 2)</text>

      <!-- Concentric capability rings -->
      <!-- Ring 3: External Adapters (dashed) -->
      <circle cx="{cx}" cy="{cy}" r="448" fill="none" stroke="{n['amber']}" stroke-width="1.3" stroke-dasharray="8,6"/>
      <!-- Ring 2: Protocol / 6 SDKs -->
      <circle cx="{cx}" cy="{cy}" r="310" fill="none" stroke="{n['sky']}" stroke-width="1.4"/>
      <!-- Ring 1: Host Capabilities (.Scheduler, Fs, Random, Clock) -->
      <circle cx="{cx}" cy="{cy}" r="215" fill="#101827" stroke="{n['emerald']}" stroke-width="1.6"/>
      <!-- Ring 0: Pure Core (caps: []) -->
      <circle cx="{cx}" cy="{cy}" r="118" fill="{n['cobalt_soft']}" stroke="{n['cobalt']}" stroke-width="2.2"/>

      <!-- Ring 0 labels -->
      <text x="{cx}" y="{cy-52}" text-anchor="middle" fill="{n['sky']}" font-family="Liberation Mono, monospace" font-size="11" font-weight="600">caps: []</text>
      <text x="{cx}" y="{cy-26}" text-anchor="middle" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">psy_types</text>
      <text x="{cx}" y="{cy-4}" text-anchor="middle" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">psy_domain</text>
      <text x="{cx}" y="{cy+18}" text-anchor="middle" fill="{n['ink']}" font-family="Liberation Mono, monospace" font-size="13" font-weight="600">psy_vision</text>
      <line x1="{cx-68}" y1="{cy+32}" x2="{cx+68}" y2="{cy+32}" stroke="{n['cobalt']}" stroke-width="1"/>
      <text x="{cx}" y="{cy+50}" text-anchor="middle" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10">inet  bm25  bitmap</text>
      <text x="{cx}" y="{cy+68}" text-anchor="middle" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="9.5">durable_actors</text>

      <!-- Ring 1 quadrant package labels -->
      <text x="{cx}" y="{cy-170}" text-anchor="middle" fill="{n['emerald']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">psy_storage</text>
      <text x="{cx}" y="{cy-152}" text-anchor="middle" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10">.Scheduler + hnsw</text>

      <text x="{cx}" y="{cy+164}" text-anchor="middle" fill="{n['emerald']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">psy_mcp</text>
      <text x="{cx}" y="{cy+182}" text-anchor="middle" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10">75 tools (catalog)</text>

      <text x="{cx-166}" y="{cy-4}" text-anchor="middle" fill="{n['emerald']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">psy_coord</text>
      <text x="{cx-166}" y="{cy+14}" text-anchor="middle" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10">actors.json</text>

      <text x="{cx+166}" y="{cy-4}" text-anchor="middle" fill="{n['emerald']}" font-family="Liberation Mono, monospace" font-size="11.5" font-weight="600">psy_backends</text>
      <text x="{cx+166}" y="{cy+14}" text-anchor="middle" fill="{n['ink_sec']}" font-family="Liberation Mono, monospace" font-size="10">surface probe</text>

      <!-- Ring 2 providers -->
      {"".join(prov_nodes)}

      <!-- Ring 3 external adapters -->
      {"".join(ext_nodes)}

      <text x="48" y="1044" fill="{n['ink_muted']}" font-family="Liberation Mono, monospace" font-size="11">Blood toolchain 0.0.25   package.lock blake3 verified   zero unaudited TLS in core</text>
    </svg>
  </section>

  <aside class="sidebar">
    <div>
      <h1>Blood-Orgy<br/>Capability Architecture</h1>
      <div class="sub">Concentric isolation rings separating pure core logic from host capabilities, agent SDKs, and external adapters.</div>
    </div>

    <div>
      <h2>Preserved invariants</h2>
      <table class="tbl">
        <tr><td>Release version</td><td class="mono">10.0.0-beta.1</td></tr>
        <tr><td>Pure packages</td><td class="mono">3</td></tr>
        <tr><td>MCP tool count</td><td class="mono">75</td></tr>
        <tr><td>Unsafe DOM sinks</td><td class="mono">0</td></tr>
        <tr><td>Forbidden UI labels</td><td class="mono">0</td></tr>
        <tr><td>Core binary budget</td><td class="mono">&lt; 8 MiB</td></tr>
        <tr><td>Agent providers</td><td class="mono">6</td></tr>
        <tr><td>ACP schema revision</td><td class="mono">507bb6e</td></tr>
      </table>
    </div>

    <div>
      <h2>Boundary legend</h2>
      <div class="leg">
        <span class="ring-chip" style="background:{n['cobalt_soft']};border:2px solid {n['cobalt']}"></span>
        <span>Ring 0: Pure core (<span class="mono">caps: []</span>)</span>
      </div>
      <div class="leg">
        <span class="ring-chip" style="background:#101827;border:1.6px solid {n['emerald']}"></span>
        <span>Ring 1: Host capability packages</span>
      </div>
      <div class="leg">
        <span class="ring-chip" style="background:{n['surface_alt']};border:1.4px solid {n['sky']}"></span>
        <span>Ring 2: ACP and provider transports</span>
      </div>
      <div class="leg">
        <span class="ring-chip" style="background:{n['surface']};border:1.3px dashed {n['amber']}"></span>
        <span>Ring 3: External subprocess adapters</span>
      </div>
    </div>

    <div class="policy-box">
      <h2 style="margin-bottom:8px">Supply-chain rule</h2>
      External tools using FFI (<span class="mono">argos</span>, <span class="mono">blood-computer-use</span>), SQLite (<span class="mono">dracula</span>), or TLS (<span class="mono">blade</span>, <span class="mono">acp-blood</span>) stay outside the core binary as MIT or Apache-2.0 subprocess adapters.
    </div>

    <div style="margin-top:auto" class="mono">
      <div style="font-size:11px;color:{n['ink_muted']};line-height:1.7">
        <div>ADR-0010 / Spec 10</div>
        <div>overlay_watch.blood &lt;= 4100 LOC</div>
        <div>find_in_path_filtered WSL-safe</div>
      </div>
    </div>
  </aside>
</body>
</html>"""


PLATES = [
    ("01-swarmsight-daylight-viewport.png", plate_01_daylight_viewport, True),
    ("02-swarmsight-obsidian-night.png", plate_02_obsidian_night, True),
    ("03-cursor-physics-and-yield-field.png", plate_03_cursor_physics, False),
    ("04-capability-architecture-diagram.png", plate_04_capability_architecture, False),
]


def find_chromium() -> str:
    env_bin = os.environ.get("BLOOD_ORGY_CHROMIUM")
    if env_bin and pathlib.Path(env_bin).exists():
        return env_bin
    cache_root = pathlib.Path.home() / ".cache" / "ms-playwright"
    pw_candidates: list[pathlib.Path] = []
    if cache_root.is_dir():
        pw_candidates.extend(sorted(cache_root.glob("chromium-*/chrome-linux64/chrome"), reverse=True))
        pw_candidates.extend(
            sorted(
                cache_root.glob("chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"),
                reverse=True,
            )
        )
    for cand in (
        *pw_candidates,
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        "/snap/bin/chromium",
    ):
        if cand and pathlib.Path(cand).exists():
            return str(cand)
    raise RuntimeError("Chromium binary not found (set BLOOD_ORGY_CHROMIUM or install Playwright Chromium)")


def render_plate(chromium: str, html: str, out_png: pathlib.Path, check_swarmsight_labels: bool) -> None:
    if check_swarmsight_labels:
        lower = html.lower()
        for forbidden in ("mission control", "blood"):
            if forbidden in lower:
                raise ValueError(f"Plate {out_png.name} contains forbidden UI label: {forbidden!r}")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = pathlib.Path(tmpdir) / f"{out_png.stem}.html"
        tmp_html.write_text(html, encoding="utf-8")
        cmd = [
            chromium,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--window-size=1920,1080",
            "--force-device-scale-factor=1",
            "--hide-scrollbars",
            f"--screenshot={out_png}",
            tmp_html.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0:
            raise RuntimeError(f"Chromium failed for {out_png.name} (rc={res.returncode}): {res.stderr.strip()}")
    if not out_png.exists() or out_png.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        raise RuntimeError(f"Rendered output {out_png} is not a valid PNG")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render Blood-Orgy Swiss-Optical visual benchmark plates.")
    parser.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent / "concept-art")
    parser.add_argument("--copy-dir", type=pathlib.Path, default=None, help="Optional secondary directory to mirror rendered PNGs.")
    args = parser.parse_args()

    chromium = find_chromium()
    for filename, builder, check_labels in PLATES:
        out_png = args.out_dir / filename
        render_plate(chromium, builder(), out_png, check_labels)
        size_kb = out_png.stat().st_size / 1024.0
        print(f"rendered {out_png} ({size_kb:.1f} KiB)")
        if args.copy_dir is not None:
            args.copy_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(out_png, args.copy_dir / filename)
    return 0


if __name__ == "__main__":
    sys.exit(main())
