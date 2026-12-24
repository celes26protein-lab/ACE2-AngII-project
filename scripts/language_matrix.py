#!/usr/bin/env python3
"""Regenerate language_matrix.svg from the languages of every public repository.

Run locally with a token:   GITHUB_TOKEN=... python scripts/language_matrix.py
In GitHub Actions the token is provided by the workflow.
"""
import json
import os
import sys
import urllib.request

USER = os.environ.get("GH_USER", "celes26protein-lab")
OUT = os.environ.get("OUT", "language_matrix.svg")
TOP = 5

# Simulation and structure files that GitHub mislabels as source code.
SKIP_LANGUAGES = {"Roff", "Rich Text Format", "TeX"}

PALETTE = ["#B56CFF", "#FBBF24", "#A3E635", "#FB923C", "#E879F9"]
BG0, BG1 = "#1a0b2e", "#03000A"
INK, ACCENT = "#E6D9FF", "#B56CFF"
MONO = "Consolas, 'SFMono-Regular', Menlo, monospace"
W, H, CX, CY, R, SW = 600, 340, 160, 190, 92, 20


def api(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "language-matrix",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    totals, page = {}, 1
    while True:
        repos = api(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner")
        if not repos:
            break
        for repo in repos:
            # Archived repositories hold content that now lives elsewhere, so
            # counting them would count the same code twice.
            if repo.get("fork") or repo.get("archived"):
                continue
            for lang, size in api(repo["languages_url"]).items():
                if lang in SKIP_LANGUAGES:
                    continue
                totals[lang] = totals.get(lang, 0) + size
        page += 1
    return totals


def svg(totals):
    items = sorted(totals.items(), key=lambda kv: -kv[1])[:TOP]
    total = sum(v for _, v in items) or 1
    circ = 2 * 3.141592653589793 * R
    gap = 3.0
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<defs>',
        f'<radialGradient id="bg" cx="0.3" cy="0.2" r="1"><stop offset="0%" stop-color="{BG0}"/>'
        f'<stop offset="100%" stop-color="{BG1}"/></radialGradient>',
        '<filter id="glow" x="-30%" y="-30%" width="160%" height="160%">'
        '<feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/>'
        '<feMergeNode in="SourceGraphic"/></feMerge></filter>',
        '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%">'
        '<feGaussianBlur stdDeviation="10"/></filter>',
        '</defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" '
        f'stroke="{ACCENT}" stroke-opacity="0.25"/>',
        f'<text x="28" y="44" fill="{ACCENT}" font-family="{MONO}" font-size="15" '
        f'font-weight="700" letter-spacing="3">LANGUAGE MATRIX</text>',
        f'<text x="28" y="62" fill="{INK}" fill-opacity="0.45" font-family="{MONO}" '
        f'font-size="11" letter-spacing="1">// usage distribution</text>',
        f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#7C83FF" stroke-opacity="0.18" '
        f'stroke-width="38" filter="url(#soft)"/>',
        f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#ffffff" stroke-opacity="0.06" '
        f'stroke-width="{SW}"/>',
    ]
    offset = 0.0
    for (name, size), col in zip(items, PALETTE):
        length = circ * size / total
        out.append(
            f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{col}" stroke-width="{SW}" '
            f'stroke-dasharray="{max(length - gap, 0):.2f} {circ:.2f}" stroke-dashoffset="{-offset:.2f}" '
            f'transform="rotate(-90 {CX} {CY})" filter="url(#glow)"/>')
        offset += length
    out += [
        f'<circle cx="{CX}" cy="{CY}" r="{R - SW*0.9:.1f}" fill="none" stroke="{ACCENT}" '
        f'stroke-opacity="0.25" stroke-dasharray="2 4"/>',
        f'<text x="{CX}" y="{CY+4}" text-anchor="middle" fill="{INK}" font-family="{MONO}" '
        f'font-size="26" font-weight="700">{len(items)}</text>',
        f'<text x="{CX}" y="{CY+22}" text-anchor="middle" fill="{ACCENT}" font-family="{MONO}" '
        f'font-size="10" letter-spacing="2">LANGS</text>',
    ]
    y = 114
    for (name, size), col in zip(items, PALETTE):
        pct = 100 * size / total
        out += [
            f'<circle cx="323" cy="{y}" r="4.5" fill="{col}" filter="url(#glow)"/>',
            f'<text x="336" y="{y+4}" fill="{INK}" font-family="{MONO}" '
            f'font-size="{11 if len(name) > 13 else 13}">{name}</text>',
            f'<text x="492" y="{y+4}" text-anchor="end" fill="{col}" font-family="{MONO}" '
            f'font-size="13" font-weight="700">{pct:.0f}%</text>',
            f'<rect x="318" y="{y+12}" width="170" height="4" rx="2" fill="#ffffff" fill-opacity="0.06"/>',
            f'<rect x="318" y="{y+12}" width="{170*size/total:.2f}" height="4" rx="2" fill="{col}"/>',
        ]
        y += 34
    out.append('</svg>')
    return "\n".join(out)


if __name__ == "__main__":
    data = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else collect()
    open(OUT, "w").write(svg(data))
    for k, v in sorted(data.items(), key=lambda kv: -kv[1])[:TOP]:
        print(f"{k:22} {v:>10,} bytes")
    print("wrote", OUT)
