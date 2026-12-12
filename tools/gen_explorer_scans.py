"""Realistic synthetic scans (normal / positive) for the course's eFAST explorer.

Writes figures/scans/<window>_<normal|positive>.svg and injects them into docs/index.html as
const SCANS (data URIs), replacing the older cartoon images. Run from repo root:
    python3 tools/gen_explorer_scans.py
"""
import sys, os, base64, re
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import ROOT
import us_render as U
import xml.dom.minidom

OUT = os.path.join(ROOT, 'figures', 'scans'); os.makedirs(OUT, exist_ok=True)
W, H = 420, 330
FONT = 'font:700 12px Helvetica,Arial,sans-serif;fill:#fff;paint-order:stroke;stroke:#000;stroke-width:3px'

def lab(x, y, t, anc='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anc}" style="{FONT}">{t}</text>'

def scan(key, pos):
    pf = f'x{key[:3]}{int(pos)}'
    cx, ay, r0, r1, a = W / 2, 6, 14, 300, 42
    s = (r1 - r0) / 300
    def X(u): return cx + u * s
    def Y(v): return ay + r0 + v * s
    defs = U.common_defs(pf, cx, ay, r1, seed=50 + len(key) + int(pos))
    labels = ''
    extra_css = ''
    if key == 'ruq':
        c = U.ruq_content(cx, ay, r0, r1, pf, fluid=pos)
        labels = lab(X(-70), Y(120), 'liver') + lab(X(70), Y(262), 'kidney') + lab(X(-140), Y(250), 'diaphragm', 'end')
        labels += lab(X(-60), Y(196), 'blood in Morison’s pouch') if pos else lab(X(-60), Y(214), 'bright interface, no gap')
        title = 'RUQ · ' + ('positive' if pos else 'normal')
    elif key == 'luq':
        c = U.luq_content(cx, ay, r0, r1, pf, fluid=pos)
        labels = lab(X(40), Y(150), 'spleen') + lab(X(90), Y(275), 'kidney')
        labels += lab(X(-20), Y(64), 'fluid under the diaphragm') if pos else lab(X(-20), Y(64), 'diaphragm hugs spleen')
        title = 'LUQ · ' + ('positive' if pos else 'normal')
    elif key == 'pelvis':
        c = U.pelvis_content(cx, ay, r0, r1, pf, fluid=pos)
        labels = lab(X(10), Y(120), 'bladder', 'middle') + lab(X(120), Y(225), 'prostate')
        labels += lab(X(-150), Y(232), 'fluid behind bladder') if pos else lab(X(-150), Y(232), 'no fluid behind bladder')
        title = 'Pelvis (sagittal) · ' + ('positive' if pos else 'normal')
    elif key == 'heart':
        c = U.cardiac_content(cx, ay, r0, r1, pf, effusion=pos)
        labels = lab(X(-150), Y(60), 'liver') + lab(X(-40), Y(150), 'RV') + lab(X(55), Y(215), 'LV')
        labels += lab(X(-150), Y(270), 'black rim = effusion') if pos else lab(X(-150), Y(270), 'pericardium hugs heart')
        title = 'Subxiphoid · ' + ('positive' if pos else 'normal')
    elif key == 'lung':
        # B-mode (left) + M-mode (right)
        cx2, ay2, r02, r12, a2 = 120, -30, 64, 300, 25
        defs = U.common_defs(pf, cx2, ay2, r12, seed=61 + int(pos))
        c, pl = U.lung_content(cx2, ay2, r02, r12, pf, sliding=False, a=a2)
        if not pos:
            band = (f'<g style="animation:{pf}s 3s ease-in-out infinite"><rect x="{cx2-90}" y="{pl+5}" width="180" height="30" fill="#9a9a9a" filter="url(#{pf}n)"/></g>')
            extra_css = f'@keyframes {pf}s{{0%,100%{{transform:translateX(-5px)}}50%{{transform:translateX(5px)}}}}'
            c += band
        defs += (f'<filter id="{pf}n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".09 .5" numOctaves="2" seed="3"/>'
                 '<feColorMatrix type="matrix" values="0 0 0 0 .8  0 0 0 0 .8  0 0 0 0 .8  1.8 0 0 0 -.5"/></filter>')
        clip, body = U.frame(pf, cx2, ay2, r02, r12, a2, c, depth_cm=10)
        defs += clip
        mx, my, mw, mh = 250, 20, 160, 250
        ply = my + (pl - (ay2 + r02)) / (r12 - r02) * mh
        m = f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" fill="#060606"/>'
        for yy, g, wd in [(6, '#d8d8d8', 2), (16, '#3a3a3a', 8), (26, '#bdbdbd', 2), (38, '#707070', 9)]:
            m += f'<rect x="{mx}" y="{my+yy}" width="{mw}" height="{wd}" fill="{g}"/>'
        m += f'<rect x="{mx}" y="{ply:.1f}" width="{mw}" height="3" fill="#f4f4f4"/>'
        if pos:
            m += f'<rect x="{mx}" y="{ply+3:.1f}" width="{mw}" height="{my+mh-ply-3:.1f}" fill="#7a7a7a" filter="url(#{pf}hl)"/>'
        else:
            m += f'<rect x="{mx}" y="{ply+3:.1f}" width="{mw}" height="{my+mh-ply-3:.1f}" fill="#8a8a8a" filter="url(#{pf}sd)"/>'
        defs += (f'<filter id="{pf}sd" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".22 .3" numOctaves="2" seed="9"/>'
                 '<feColorMatrix type="matrix" values="0 0 0 0 .62  0 0 0 0 .62  0 0 0 0 .62  1.6 0 0 0 -.45"/><feGaussianBlur stdDeviation=".6"/></filter>'
                 f'<filter id="{pf}hl" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".0005 .45" numOctaves="2" seed="7"/>'
                 '<feColorMatrix type="matrix" values="0 0 0 0 .7  0 0 0 0 .7  0 0 0 0 .7  2.4 0 0 0 -.9"/></filter>')
        labels = (lab(cx2 - 40, pl - 30, 'rib', 'end') + lab(cx2 + 40, pl - 30, 'rib') + lab(cx2 + 4, pl + 18, 'pleural line')
                  + lab(mx + 6, my + mh + 18, 'M-mode: ' + ('barcode' if pos else 'seashore')))
        title = 'Anterior chest · ' + ('no sliding (pneumothorax)' if pos else 'sliding present')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><style>{extra_css}</style><defs>{defs}</defs>'
               f'<rect width="{W}" height="{H}" fill="#0b0f12"/>{body}{m}{labels}'
               f'<text x="10" y="{H-10}" style="font:11px Helvetica,Arial;fill:#8fa0aa">{title} · synthetic image</text></svg>')
        return svg
    clip, body = U.frame(pf, cx, ay, r0, r1, a, c, depth_cm=16)
    defs += clip
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><style>{extra_css}</style><defs>{defs}</defs>'
            f'<rect width="{W}" height="{H}" fill="#0b0f12"/>{body}{labels}'
            f'<text x="10" y="{H-10}" style="font:11px Helvetica,Arial;fill:#8fa0aa">{title} · synthetic image · head on left</text></svg>')

scans = {}
for key in ['ruq', 'luq', 'pelvis', 'heart', 'lung']:
    for pos in (False, True):
        svg = scan(key, pos)
        xml.dom.minidom.parseString(svg)
        name = f'{key}_{"positive" if pos else "normal"}'
        open(os.path.join(OUT, name + '.svg'), 'w').write(svg)
        scans[name] = 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()

p = os.path.join(ROOT, 'docs', 'index.html'); h = open(p).read()
h = re.sub(r'\nconst SCANS=\{.*?\};\n', '\n', h, flags=re.S)
js = '\nconst SCANS=' + '{' + ','.join(f'"{k}":"{v}"' for k, v in scans.items()) + '};\n'
new_us = ('function us(kind,pos){const k=kind+(pos?"_positive":"_normal");'
          'return `<img src="${SCANS[k]}" alt="Synthetic ultrasound, ${kind}, ${pos?"positive":"normal"}" style="width:100%;height:auto;border-radius:10px;background:#0b0f12;display:block">`}')
h = re.sub(r'function us\(kind,pos\)\{.*?\n(?=function showWin)', new_us + '\n', h, flags=re.S)
i = h.index('function us(kind,pos)')
h = h[:i] + js.lstrip('\n') + h[i:]
open(p, 'w').write(h)
print('wrote', len(scans), 'scans; index.html', len(h))
