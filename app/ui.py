"""Reusable styling and HTML components."""

from html import escape

import streamlit as st

VERSION = "v1.0.0"

CSS = """<style>
.block-container{padding-top:4.5rem;max-width:1400px}
.brand{display:flex;gap:10px;align-items:center;font-weight:600;line-height:1.3}
.logo{background:#3B82F6;border-radius:8px;padding:7px 10px;color:#fff}
.head{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;
 border-bottom:1px solid #243047;padding-bottom:14px}
.head h1{font-size:1.6rem;margin:0;padding:0}.muted{color:#94A3B8;font-size:.82rem}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}
.card{background:#131C2E;border:1px solid #243047;border-radius:12px;padding:16px;margin-bottom:12px}
.kpi{border-top:2px solid var(--c);margin:0}.kpi b{display:block;font-size:1.6rem;margin:4px 0}
.rec{border-left:3px solid var(--c)}.pill{color:var(--c);border:1px solid var(--c);
 border-radius:20px;padding:1px 9px;font-size:.75rem;float:right}
.rec p{margin:8px 0 0;font-size:.9rem}
</style>"""


def setup():
    st.html(CSS)


def brand():
    st.html('<div class="brand"><span class="logo">◆</span>'
            '<span>XAI Business<br>Decision Platform</span></div>')


def header(title, subtitle, period, updated):
    st.html(f'<div class="head"><div><h1>{escape(title)}</h1>'
            f'<div class="muted">{escape(subtitle)}</div></div>'
            f'<div class="muted">Period: {escape(period)}<br>'
            f'Data file updated: {escape(updated)}</div></div>')


def kpi_cards(cards):
    """cards: (icon, label, value, note, colour)."""
    body = "".join(
        f'<div class="card kpi" style="--c:{colour}"><span class="muted">{icon} {label}</span>'
        f'<b>{value}</b><span class="muted">{note}</span></div>'
        for icon, label, value, note, colour in cards)
    st.html(f'<div class="kpis">{body}</div>')


def recommendation_card(row):
    colour = "#F87171" if row["severity"] == "High" else "#FBBF24"
    r = {k: escape(str(v)) for k, v in row.items()}
    st.html(f'<div class="card rec" style="--c:{colour}">'
            f'<span class="pill">{r["severity"]}</span>'
            f'<span class="muted">{r["rule_id"]} · {r["level"]}</span><br><b>{r["entity"]}</b>'
            f'<p><span class="muted">Evidence</span><br>{r["evidence"]}</p>'
            f'<p><span class="muted">Recommended action</span><br>{r["recommendation"]}</p>'
            f'<p class="muted">Caveat: {r["caveat"]}</p></div>')


def money(value):
    return f"-${abs(value):,.2f}" if value < 0 else f"${value:,.2f}"
def percentage(value, decimals=2):
    """Format a numeric value as a percentage."""
    return f"{value:.{decimals}f}%"