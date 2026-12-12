"""Fig. 10 (animated): the lethal diamond — hypothermia, acidosis, coagulopathy, hypocalcaemia —
each worsening bleeding, and bleeding worsening each. Isometric platform with four tiles and a
pulsing core; animated flows around the cycle. Targets from the 2023 European guideline.
Run: python3 tools/gen_fig10_lethal_diamond.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import Iso, wrap, save, tbox, shade

W, H = 1200, 760
I = Iso(40, 600, 230)
b, defs = [], ''
b.append('<text x="30" y="38" class="h">The lethal diamond: why bleeding gets harder to stop</text>')
b.append('<text x="30" y="60" class="s">Each corner worsens clotting and so worsens bleeding; more bleeding and more transfusion worsen each corner. Breaking the cycle is part of damage control resuscitation.</text>')
# platform
b.append(f'<polygon points="{I.pts((-1,-1,0),(11,-1,0),(11,11,0),(-1,11,0))}" fill="#000" opacity=".08" filter="url(#f10-blur)" transform="translate(0 14)"/>')
b.append(I.box(-1, -1, -0.5, 12, 12, 0.5, '#f4f7f9', '#dfe6eb', '#cfd8de'))
# tiles at four corners of a diamond (in iso, corners of the square appear as a diamond)
TILES = [
    ('hypo', (0.2, 0.2), '#3f8fd1', 'Hypothermia', ['Core &lt; 35 °C (definitions vary)', 'Clotting enzymes slow,', 'platelets work poorly', 'Guideline: rewarm to 36–37 °C']),
    ('acid', (7.8, 0.2), '#7a5bd1', 'Acidosis', ['Lactate ↑, base deficit ↑', 'Enzyme activity falls', 'Guideline: monitor lactate', 'or base deficit']),
    ('coag', (7.8, 7.8), '#a3122a', 'Coagulopathy', ['PT ratio &gt; 1.2 (&gt; 1.5 severe)', 'Fibrinogen falls first', 'Guideline: TXA ≤ 3 h; fibrinogen', 'if ≤ 1.5 g/L; balanced blood']),
    ('calc', (0.2, 7.8), '#d9822b', 'Hypocalcaemia', ['Citrate in blood binds Ca²⁺', 'Ca²⁺ is a clotting cofactor', 'Guideline: keep ionised', 'Ca²⁺ normal (CaCl₂)']),
]
centers = {}
for key, (x, y), col, name, lines in TILES:
    b.append(I.box(x, y, 0, 2.0, 2.0, 0.55, shade(col, .55), shade(col, .25), shade(col, .05), extra=f'class="f10-t f10-{key}"'))
    cx, cy = I.p(x + 1, y + 1, 0.55)
    centers[key] = (cx, cy)
# icons on tiles
cx, cy = centers['hypo']
b.append(f'<g transform="translate({cx} {cy-34})"><rect x="-6" y="-26" width="12" height="44" rx="6" fill="#fff" stroke="#2b5f8a" stroke-width="2"/>'
         f'<circle cx="0" cy="22" r="10" fill="#3f8fd1" stroke="#2b5f8a" stroke-width="2"/><rect x="-2.5" y="-6" width="5" height="26" fill="#3f8fd1"><animate attributeName="y" values="-14;-2;-14" dur="4s" repeatCount="indefinite"/><animate attributeName="height" values="34;22;34" dur="4s" repeatCount="indefinite"/></rect>'
         '<path d="M14 -20 l6 0 M14 -10 l6 0 M14 0 l6 0" stroke="#2b5f8a" stroke-width="2"/></g>')
cx, cy = centers['acid']
b.append(f'<g transform="translate({cx} {cy-40})"><rect x="-24" y="-20" width="48" height="36" rx="6" fill="#fff" stroke="#4f3a99" stroke-width="2"/>'
         f'<text x="0" y="5" text-anchor="middle" style="font:700 15px Helvetica,Arial;fill:#4f3a99">pH 7.1</text>'
         f'<path d="M0 16 L0 34" stroke="#4f3a99" stroke-width="3"/></g>')
cx, cy = centers['coag']
b.append(f'<g transform="translate({cx} {cy-44})"><path d="M0 -26 C10 -10 20 2 20 14 C20 26 10 34 0 34 C-10 34 -20 26 -20 14 C-20 2 -10 -10 0 -26 Z" fill="#c4202f" stroke="#6b0010" stroke-width="2"/>'
         '<path d="M-10 12 L10 4 M-8 22 L12 14 M-12 4 L4 -4" stroke="#ffd2d6" stroke-width="2" stroke-dasharray="3 3" opacity=".9"/></g>')
cx, cy = centers['calc']
b.append(f'<g transform="translate({cx} {cy-40})"><circle r="22" fill="#fff" stroke="#9a5515" stroke-width="2"/>'
         f'<text x="0" y="6" text-anchor="middle" style="font:700 15px Helvetica,Arial;fill:#9a5515">Ca²⁺</text>'
         '<circle r="28" fill="none" stroke="#d9822b" stroke-width="2" stroke-dasharray="4 5"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="8s" repeatCount="indefinite"/></circle></g>')
# central core: bleeding
ccx, ccy = I.p(5, 5, 0)
b.append(I.box(3.9, 3.9, 0, 2.2, 2.2, 0.35, '#e9c7c9', '#cf9da1', '#b98488'))
pcx, pcy = I.p(5, 5, 0.35)
b.append(f'<ellipse cx="{pcx:.1f}" cy="{pcy:.1f}" rx="58" ry="33" fill="url(#f10-pool)"><animate attributeName="rx" values="50;62;50" dur="1.6s" repeatCount="indefinite"/><animate attributeName="ry" values="28;36;28" dur="1.6s" repeatCount="indefinite"/></ellipse>')
for k, dly in enumerate((0, .55, 1.1)):
    b.append(f'<path d="M{pcx+30:.1f} {pcy-64:.1f} q-6 12 0 18 q6 -6 0 -18 z" fill="#a3122a"><animateTransform attributeName="transform" type="translate" values="0 0;0 46" dur="1.65s" begin="{dly}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.8;1" dur="1.65s" begin="{dly}s" repeatCount="indefinite"/></path>')
b.append(f'<text x="{pcx:.1f}" y="{pcy+6:.1f}" text-anchor="middle" class="t" style="font-size:16px;fill:#ffffff;letter-spacing:.06em">BLEEDING</text>')
# flows: tile -> core (worsens bleeding), core -> tile (bleeding/transfusion worsens), and around the ring
def curve(p, q, bend=0):
    mx, my = (p[0]+q[0])/2, (p[1]+q[1])/2 + bend
    return f'M{p[0]:.1f} {p[1]:.1f} Q{mx:.1f} {my:.1f} {q[0]:.1f} {q[1]:.1f}'
order = ['hypo', 'acid', 'coag', 'calc']
for i, k in enumerate(order):
    a = centers[k]; c = centers[order[(i + 1) % 4]]
    b.append(f'<path d="{curve(a, c, -10)}" stroke="#56606a" stroke-width="2.2" fill="none" class="f10-ring" marker-end="url(#f10-ar)"/>')
    p0 = (a[0] + (pcx - a[0]) * .22, a[1] + (pcy - a[1]) * .22); p1 = (a[0] + (pcx - a[0]) * .70, a[1] + (pcy - a[1]) * .70)
    b.append(f'<path d="{curve(p0, p1, 0)}" stroke="#a3122a" stroke-width="3" fill="none" class="f10-in" opacity=".85" marker-end="url(#f10-ar2)"/>')
# side cards
pos = {'hypo': (30, 110, 'start'), 'acid': (930, 110, 'start'), 'coag': (930, 470, 'start'), 'calc': (30, 470, 'start')}
for key, (x, y), col, name, lines in TILES:
    px, py, an = pos[key]
    b.append(tbox(px, py, 240, 128, '#ffffff', shade(col, .4), 12))
    b.append(f'<rect x="{px}" y="{py}" width="6" height="128" rx="3" fill="{col}"/>')
    b.append(f'<text x="{px+18}" y="{py+28}" class="t" style="font-size:16px;fill:{shade(col,-.2)}">{name}</text>')
    for j, ln in enumerate(lines):
        st = 'fill:#151a1e;font-weight:700' if ln.startswith('Guideline') or j == 3 else ''
        b.append(f'<text x="{px+18}" y="{py+52+j*18}" class="s" style="font-size:12.5px;{st}">{ln}</text>')
    tcx, tcy = centers[key]
    ax = px + 240 if px < 600 else px
    b.append(f'<path d="M{ax} {py+64} L{tcx:.1f} {tcy:.1f}" stroke="{shade(col,.3)}" stroke-width="1.2" stroke-dasharray="3 3"/>')
b.append(tbox(30, 650, 1140, 80, '#f6f8f9', '#d5dce1', 12))
b.append('<text x="48" y="676" class="k">WHAT BREAKS THE CYCLE (DAMAGE CONTROL RESUSCITATION)</text>')
b.append('<text x="48" y="700" class="s" style="fill:#151a1e">Stop the bleeding early (pressure, tourniquet, binder, surgery, embolisation) · limit crystalloid · balanced blood products · TXA within 3 h</text>')
b.append('<text x="48" y="719" class="s" style="fill:#151a1e">· fibrinogen and calcium replacement · warm the patient and all fluids · permissive hypotension until bleeding is controlled (not in severe head injury).</text>')
css = ('.f10-ring{stroke-dasharray:8 8;animation:f10-d 1.4s linear infinite}.f10-in{stroke-dasharray:10 10;animation:f10-d 1s linear infinite}'
       '@keyframes f10-d{to{stroke-dashoffset:-32}}'
       '.f10-t{animation:f10-pulse 6s ease-in-out infinite}@keyframes f10-pulse{0%,100%{opacity:1}50%{opacity:.82}}'
       '.f10-acid{animation-delay:1.5s}.f10-coag{animation-delay:3s}.f10-calc{animation-delay:4.5s}'
       '@media (prefers-reduced-motion:reduce){.f10-ring,.f10-in,.f10-t{animation:none}}')
defs = ('<filter id="f10-blur" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="10"/></filter>'
        '<radialGradient id="f10-pool" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#e0303f"/><stop offset=".6" stop-color="#9b0b18"/><stop offset="1" stop-color="#5c0009"/></radialGradient>'
        '<marker id="f10-ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#56606a"/></marker>'
        '<marker id="f10-ar2" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#a3122a"/></marker>')
svg = wrap(W, H, 'The lethal diamond: hypothermia, acidosis, coagulopathy and hypocalcaemia', css, ''.join(b), defs)
save('fig10_lethal_diamond', svg, W, H, t_png=1.0)
