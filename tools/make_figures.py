"""Build standalone, publication-ready figures (SVG + high-resolution PNG).

Usage (from the repository root):
    python3 tools/gen_body5.py        # regenerates figures/_body5_defs.html (body + organs)
    python3 tools/make_figures.py     # writes figures/*.svg and, if Playwright is installed, figures/*.png

PNG export needs:  pip install playwright && python3 -m playwright install chromium
"""
import asyncio, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, 'figures')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

defs_html = open(os.path.join(FIG, '_body5_defs.html')).read()
# turn the hidden <svg><defs>...</defs></svg> block into plain <defs>...</defs>
inner = re.search(r'<defs>(.*)</defs>', defs_html, re.S).group(1)
DEFS = f'<defs>{inner}</defs>'
FONT = "Helvetica, Arial, sans-serif"
CREDIT = "Original illustration, trauma_101 project. Schematic, not to scale."

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">\n<title>{title}</title>\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{DEFS}\n{body}\n</svg>\n')

# ---------------- Figure 1: labelled anatomy with eFAST windows ----------------
# body coordinates -> figure coordinates (torso crop)
CX0, CY0, CW, CH = 30, 150, 300, 380      # crop in body coordinates
FX, FY, FW = 300, 60, 400                 # placement in the figure
S = FW / CW
FH = CH * S
def T(x, y): return (FX + (x - CX0) * S, FY + (y - CY0) * S)

organs = [  # (label, body x, body y, side)
    ('Trachea', 180, 200, 'L'), ('Right lung', 118, 262, 'L'), ('Diaphragm', 112, 322, 'L'),
    ('Liver', 122, 345, 'L'), ('Gallbladder', 156, 372, 'L'), ('Right kidney (retroperitoneal)', 112, 384, 'L'),
    ('Ascending colon', 116, 445, 'L'), ('Small intestine', 170, 448, 'L'),
    ('Left lung', 246, 262, 'R'), ('Heart', 214, 292, 'R'), ('Stomach', 248, 352, 'R'),
    ('Spleen', 280, 356, 'R'), ('Pancreas (retroperitoneal)', 222, 366, 'R'),
    ('Descending colon', 252, 445, 'R'), ('Bladder', 192, 470, 'R')]
wins = [(1, 'Pericardial (subxiphoid)', 180, 316), (2, 'RUQ: hepatorenal recess', 95, 355),
        (3, 'LUQ: splenorenal recess', 265, 348), (4, 'Pelvic (suprapubic)', 180, 461),
        (5, 'Right anterior chest', 120, 229), (6, 'Left anterior chest', 240, 229)]

W, H = 1000, int(FY + FH + 170)
parts = [f'<svg x="{FX}" y="{FY}" width="{FW}" height="{FH:.0f}" viewBox="{CX0} {CY0} {CW} {CH}" overflow="hidden"><use href="#bodyFull" xlink:href="#bodyFull"/></svg>']
# labels with leader lines, spaced evenly on each side
for side in 'LR':
    items = [o for o in organs if o[3] == side]
    items.sort(key=lambda o: o[2])
    n = len(items)
    for k, (lab, x, y, _) in enumerate(items):
        px, py = T(x, y)
        ly = FY + 20 + k * (FH - 40) / max(n - 1, 1)
        if side == 'L':
            tx = FX - 30
            parts.append(f'<path d="M{px:.1f} {py:.1f} L{FX-10:.1f} {ly:.1f} L{tx+6:.1f} {ly:.1f}" stroke="#333" stroke-width="1" fill="none"/>'
                         f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="#333"/>'
                         f'<text x="{tx:.1f}" y="{ly+5:.1f}" text-anchor="end" font-size="16" fill="#111">{lab}</text>')
        else:
            tx = FX + FW + 30
            parts.append(f'<path d="M{px:.1f} {py:.1f} L{FX+FW+10:.1f} {ly:.1f} L{tx-6:.1f} {ly:.1f}" stroke="#333" stroke-width="1" fill="none"/>'
                         f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="#333"/>'
                         f'<text x="{tx:.1f}" y="{ly+5:.1f}" font-size="16" fill="#111">{lab}</text>')
for n, lab, x, y in wins:
    px, py = T(x, y)
    parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="15" fill="#0d5c63" stroke="#fff" stroke-width="3"/>'
                 f'<text x="{px:.1f}" y="{py+5.5:.1f}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">{n}</text>')
# legend
ly0 = FY + FH + 40
parts.append(f'<text x="60" y="{ly0:.0f}" font-size="17" font-weight="700" fill="#111">eFAST windows</text>')
for i, (n, lab, _, _) in enumerate(wins):
    col, row = i % 3, i // 3
    x = 60 + col * 300; y = ly0 + 34 + row * 34
    parts.append(f'<circle cx="{x+12}" cy="{y-5}" r="12" fill="#0d5c63"/><text x="{x+12}" y="{y}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">{n}</text>'
                 f'<text x="{x+32}" y="{y}" font-size="15" fill="#111">{lab}</text>')
parts.append(f'<text x="{W-20}" y="{H-14}" text-anchor="end" font-size="11" fill="#666">{CREDIT} Patient\'s right is on the viewer\'s left.</text>')
fig1 = svg(W, H, '\n'.join(parts), 'Thoraco-abdominal anatomy with eFAST windows')

# ---------------- Figure 2: full body (unlabelled) ----------------
fig2 = svg(500, 1300, '<svg x="40" y="30" width="420" height="1240" viewBox="0 -10 360 1040"><use href="#bodyFull" xlink:href="#bodyFull"/></svg>'
           f'<text x="480" y="1290" text-anchor="end" font-size="11" fill="#666">{CREDIT}</text>', 'Anterior view, organs in situ')

# ---------------- Figures 3-4: circulation control loop, probe cross-section ----------------
page = open(os.path.join(ROOT, 'docs', 'index.html')).read()
def grab(start):
    i = page.index(start); return page[i:page.index('</svg>', i) + 6]
CIRC = grab('<svg viewBox="0 0 700 360"')
PROBE = grab('<svg id="pe"')
anat2 = open(os.path.join(ROOT, 'tools', 'anat2_defs.html')).read()
extra = re.search(r'<defs>(.*)</defs>', anat2, re.S).group(1)
def svg2(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">\n'
            f'<title>{title}</title>\n<rect width="{w}" height="{h}" fill="#fff"/>\n<defs>{extra}</defs>\n'
            '<style>text{font-family:Helvetica,Arial,sans-serif;fill:#151a1e;font-size:12.5px}text.h{font-weight:700;font-size:13.5px}</style>\n'
            f'{body}\n</svg>\n')
circ = CIRC.replace('width="100%"', '').replace('class="circ"', '')
probe = PROBE.replace('width="100%"', '').replace('var(--ink)', '#151a1e').replace('var(--red)', '#a3122a').replace('var(--teal)', '#0d5c63').replace('var(--mut)', '#56606a')
fig3 = svg2(700, 380, circ.replace('<svg ', '<svg x="0" y="10" width="700" height="360" ', 1), 'Circulation as a control loop in hemorrhage')
fig4 = svg2(780, 320, probe.replace('<svg ', '<svg x="0" y="10" width="770" height="300" ', 1), 'Ultrasound probe and beam, cross-section through Morison\'s pouch')

out = {'fig1_efast_windows_labelled': fig1, 'fig2_body_anterior': fig2,
       'fig3_circulation_control_loop': fig3, 'fig4_probe_cross_section': fig4}
for k, v in out.items():
    open(os.path.join(FIG, k + '.svg'), 'w').write(v)
print('SVGs written:', ', '.join(out))

async def png():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for k, v in out.items():
            w, h = [int(float(x)) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', v).groups()]
            pg = await b.new_page(device_scale_factor=3, viewport={'width': w, 'height': h})
            await pg.set_content('<html><body style="margin:0">' + v.split('?>')[-1] + '</body></html>')
            await pg.wait_for_timeout(500)
            await pg.locator('body > svg').screenshot(path=os.path.join(FIG, k + '.png'), timeout=120000)
            await pg.close()
        await b.close()
try:
    asyncio.run(png()); print('PNGs written at 3x scale')
except ImportError:
    print('Playwright not installed: skipped PNG export')
