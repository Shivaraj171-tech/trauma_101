"""Fig. 7 (animated): lung sliding vs pneumothorax, with B-mode and M-mode.

Top: isometric chest-wall blocks. Normal: the visceral pleura (lung surface) slides against the parietal
pleura with breathing. Pneumothorax: air separates the layers; nothing slides under the probe.
Bottom: synthetic B-mode (bat sign, pleural line, A-lines) and scrolling M-mode traces:
'seashore' (normal) vs 'barcode/stratosphere' (pneumothorax).
Run:  python3 tools/gen_fig7_lung_sliding.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import Iso, wrap, save, tbox, callout, shade
import us_render as U

W, H, T = 1200, 860, 4.0
b, defs = [], ''
css = '''
.f7-slide{animation:f7-slide 4s ease-in-out infinite}
@keyframes f7-slide{0%,100%{transform:translateX(-9px)}50%{transform:translateX(9px)}}
.f7-slideB{animation:f7-slideB 4s ease-in-out infinite}
@keyframes f7-slideB{0%,100%{transform:translateX(-6px)}50%{transform:translateX(6px)}}
.f7-breath{animation:f7-breath 4s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}
@keyframes f7-breath{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.03)}}
.f7-scroll{animation:f7-scroll 8s linear infinite}
@keyframes f7-scroll{from{transform:translateX(0)}to{transform:translateX(-300px)}}
.f7-air{animation:f7-air 3s ease-in-out infinite}
@keyframes f7-air{0%,100%{opacity:.55}50%{opacity:.8}}
@media (prefers-reduced-motion:reduce){.f7-slide,.f7-slideB,.f7-breath,.f7-scroll,.f7-air{animation:none}}
'''
b.append('<text x="30" y="38" class="h">Lung sliding and pneumothorax</text>')
b.append('<text x="30" y="60" class="s">Probe in the 2nd–3rd intercostal space, mid-clavicular line, longitudinal (the highest point of the chest in a supine patient, where air collects).</text>')

def block(ox, ptx):
    I = Iso(24, ox, 250)
    out = []
    X1, Y1 = 9, 3
    lay = [('skin', 6.0, 5.8, '#e8b49b'), ('fat', 5.8, 5.3, '#f2d68e'), ('muscle', 5.3, 4.3, '#c46462')]
    for n, zt, zb, c in lay:
        out.append(I.poly([(0, Y1, zb), (X1, Y1, zb), (X1, Y1, zt), (0, Y1, zt)], c))
        out.append(I.poly([(X1, 0, zb), (X1, Y1, zb), (X1, Y1, zt), (X1, 0, zt)], shade(c, -.22)))
    out.append(I.poly([(0, 0, 6), (X1, 0, 6), (X1, Y1, 6), (0, Y1, 6)], '#efc0a9'))
    # parietal pleura
    out.append(I.poly([(0, Y1, 4.2), (X1, Y1, 4.2), (X1, Y1, 4.3), (0, Y1, 4.3)], '#f4f4f4'))
    out.append(I.poly([(X1, 0, 4.2), (X1, Y1, 4.2), (X1, Y1, 4.3), (X1, 0, 4.3)], '#dcdcdc'))
    lung_top = 2.9 if ptx else 4.2
    if ptx:  # air gap
        out.append(f'<g class="f7-air">' + I.poly([(0, Y1, lung_top), (X1, Y1, lung_top), (X1, Y1, 4.2), (0, Y1, 4.2)], 'url(#f7-airg)')
                   + I.poly([(X1, 0, lung_top), (X1, Y1, lung_top), (X1, Y1, 4.2), (X1, 0, 4.2)], 'url(#f7-airg)') + '</g>')
    # lung
    lungF = I.poly([(0, Y1, 0), (X1, Y1, 0), (X1, Y1, lung_top), (0, Y1, lung_top)], 'url(#f7-lung)')
    lungR = I.poly([(X1, 0, 0), (X1, Y1, 0), (X1, Y1, lung_top), (X1, 0, lung_top)], '#b9737b')
    out.append(lungR)
    out.append(f'<g clip-path="url(#f7-lc{ox})">' + lungF)
    # alveolar texture (moves with breathing if normal)
    tex = ''
    import random; random.seed(ox)
    for k in range(90):
        xx = random.uniform(-.4, X1 + .4); zz = random.uniform(.2, lung_top - .15)
        X_, Y_ = I.p(xx, Y1, zz)
        tex += f'<circle cx="{X_:.1f}" cy="{Y_:.1f}" r="{random.uniform(2,4.5):.1f}" fill="#f6c9cd" stroke="#c98088" stroke-width=".7" opacity=".85"/>'
    vp = I.poly([(-1, Y1, lung_top - .08), (X1 + 1, Y1, lung_top - .08), (X1 + 1, Y1, lung_top), (-1, Y1, lung_top)], '#ffffff')
    out.append((f'<g class="f7-slide">{tex}{vp}</g>' if not ptx else f'<g>{tex}{vp}</g>') + '</g>')
    defs_ = f'<clipPath id="f7-lc{ox}"><polygon points="{I.pts((0, Y1, 0), (X1, Y1, 0), (X1, Y1, lung_top), (0, Y1, lung_top))}"/></clipPath>'
    # ribs (cross-sections on the front face) + rib running back on the top
    for rx in (1.6, 7.4):
        X_, Y_ = I.p(rx, Y1, 4.75)
        out.append(f'<ellipse cx="{X_:.1f}" cy="{Y_:.1f}" rx="15" ry="11" fill="url(#f7-bone)" stroke="#bda98a"/>'
                   f'<ellipse cx="{X_:.1f}" cy="{Y_:.1f}" rx="9" ry="6.5" fill="#e9d3a6"/>'
                   f'<text x="{X_+20:.1f}" y="{Y_+4:.1f}" class="w" style="font-size:11px;paint-order:stroke;stroke:#7a2f2e;stroke-width:3px">rib</text>')
    # probe on top between ribs
    px = 4.5
    out.append(I.box(px - .7, Y1 - 1.0, 6.0, 1.4, 1.0, .25, '#9aa7b1', '#7d8a94', '#6b7882'))
    out.append(I.box(px - .5, Y1 - .85, 6.25, 1.0, .7, 1.7, '#dfe5ea', '#c4ccd3', '#aeb8c0'))
    fan = I.pts((px - .45, Y1, 6), (px + .45, Y1, 6), (px + 1.4, Y1, 1.2), (px - 1.4, Y1, 1.2))
    out.append(f'<polygon points="{fan}" fill="#ffffff" opacity=".16"/>')
    # outline
    out.append(f'<path d="{I.path([(0,Y1,0),(X1,Y1,0),(X1,0,0),(X1,0,6),(0,0,6),(0,Y1,6)], True)}" fill="none" stroke="#5a3a32" stroke-width="1.1"/>')
    labels = []
    a = I.p(0, Y1, 4.25); labels.append((a, 'Parietal pleura'))
    a2 = I.p(0, Y1, lung_top - .05); labels.append((a2, 'Visceral pleura' + (' (lung surface)' if not ptx else ', lung pushed away')))
    if ptx:
        a3 = I.p(0, Y1, (lung_top + 4.2) / 2); labels.append((a3, 'Air in the pleural space'))
    return ''.join(out), defs_, labels, I

for k, (ox, ptx, title) in enumerate([(300, False, 'NORMAL: lung sliding present'), (880, True, 'PNEUMOTHORAX: no sliding')]):
    body, dd, labs, I = block(ox, ptx)
    defs += dd
    b.append(f'<text x="{ox-260}" y="96" class="k" style="font-size:13px;fill:{"#1f7a4a" if not ptx else "#a3122a"}">{title}</text>')
    b.append(body)
    for i, ((x, y), t) in enumerate(labs):
        if not ptx: y = y + (-9 if i == 0 else 9)
        b.append(f'<path d="M{x:.1f} {y:.1f} L{x-24:.1f} {y:.1f}" stroke="#56606a"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#56606a"/>'
                 f'<text x="{x-28:.1f}" y="{y+4:.1f}" text-anchor="end" class="s" style="font-size:11.5px;fill:#151a1e">{t}</text>')
    if not ptx:
        x, y = I.p(0, 3, 1.0)
        b.append(f'<text x="{x-10:.1f}" y="{y:.1f}" text-anchor="end" class="s" style="font-size:11.5px">lung surface slides with each breath</text>')
        b.append(f'<g class="f7-slide"><path d="M{x-120:.1f} {y+16:.1f} h60" stroke="#1f7a4a" stroke-width="2.5" marker-end="url(#f7-ar)" marker-start="url(#f7-al)"/></g>')
    else:
        x, y = I.p(0, 3, 1.0)
        b.append(f'<text x="{x-10:.1f}" y="{y:.1f}" text-anchor="end" class="s" style="font-size:11.5px">air blocks the beam: no sliding seen</text>')

# ---------- B-mode + M-mode panels
def panel(x0, ptx, seed):
    global defs
    y0, w, h = 440, 540, 384
    out = [tbox(x0, y0, w, h, '#14181b', '#14181b', 14)]
    out.append(f'<text x="{x0+16}" y="{y0+22}" class="k" style="fill:#cfd8de">B-MODE</text>')
    out.append(f'<text x="{x0+262}" y="{y0+22}" class="k" style="fill:#cfd8de">M-MODE (ONE LINE OVER TIME)</text>')
    cx, ay, r0, r1, a = x0 + 128, y0 - 24, 64, 314, 25
    pf = f'f7u{seed}'
    defs += U.common_defs(pf, cx, ay, r1, seed=seed)
    c, pl = U.lung_content(cx, ay, r0, r1, pf, sliding=False, a=a)
    # sliding texture below pleural line (moving noise band) for the normal case
    band = (f'<g clip-path="url(#f7-bc{seed})"><g class="{"f7-slideB" if not ptx else ""}"><rect x="{cx-140}" y="{pl+5}" width="280" height="34" fill="#9a9a9a" filter="url(#f7-n{seed})"/></g></g>')
    rr_ = pl - ay
    defs += f'<clipPath id="f7-bc{seed}"><path d="{U.sector_path(cx, ay, rr_ + 5, rr_ + 40, 0, -a*.42, a*.42)}"/></clipPath>'
    clip, body = U.frame(pf, cx, ay, r0, r1, a, c + band, depth_cm=10)
    defs += clip + (f'<filter id="f7-n{seed}" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".09 .5" numOctaves="2" seed="{seed}"/>'
                    '<feColorMatrix type="matrix" values="0 0 0 0 .8  0 0 0 0 .8  0 0 0 0 .8  1.8 0 0 0 -.5"/></filter>')
    out.append(body)
    out.append(f'<path d="M{cx} {ay+r0} L{cx} {ay+r1}" stroke="#ffd166" stroke-width="1.5" stroke-dasharray="4 4"/>')
    def lab(x, y, t, anc='start'):
        return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anc}" class="w" style="font-size:11px;paint-order:stroke;stroke:#000;stroke-width:3px">{t}</text>'
    out.append(lab(cx - 70, pl - 22, 'rib'))
    out.append(lab(cx + 48, pl - 22, 'rib'))
    out.append(lab(cx + 4, pl + 18, 'pleural line'))
    s_ = (r1 - r0) / 300
    out.append(lab(cx + 8, ay + r0 + (pl - ay - r0) * 2 + 16, 'A-lines'))
    # M-mode strip
    mx, my, mw, mh = x0 + 262, y0 + 36, 262, 300
    out.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" fill="#060606"/>')
    depth_px = (pl - (ay + r0)) / (r1 - r0) * mh
    ply = my + depth_px * 1.0
    content = ''
    # above pleura: horizontal static lines (tissue layers)
    for k, (yy, g, wdt) in enumerate([(8, '#d8d8d8', 3), (22, '#3a3a3a', 10), (34, '#bdbdbd', 2), (48, '#707070', 12), (64, '#c8c8c8', 2.5)]):
        content += f'<rect x="{mx}" y="{my+yy*depth_px/75:.1f}" width="{mw*3}" height="{wdt}" fill="{g}"/>'
    content += f'<rect x="{mx}" y="{my+5}" width="{mw*3}" height="{ply-my-8:.1f}" fill="#5c5c5c" opacity=".55" filter="url(#f7-hl{seed})"/>'
    content += f'<rect x="{mx}" y="{ply:.1f}" width="{mw*3}" height="4" fill="#f4f4f4"/>'
    if not ptx:  # sand: granular speckle below pleura
        content += f'<rect x="{mx}" y="{ply+4:.1f}" width="{mw*3}" height="{my+mh-ply-4:.1f}" fill="#8a8a8a" filter="url(#f7-sand{seed})"/>'
    else:  # barcode: horizontal lines below pleura
        content += f'<rect x="{mx}" y="{ply+4:.1f}" width="{mw*3}" height="{my+mh-ply-4:.1f}" fill="#7a7a7a" filter="url(#f7-hl{seed})"/>'
        for m in (2, 3):
            content += f'<rect x="{mx}" y="{my + depth_px*m:.1f}" width="{mw*3}" height="3" fill="#cfcfcf" opacity=".6"/>'
    out.append(f'<g clip-path="url(#f7-mc{seed})"><g class="f7-scroll">{content}</g></g>')
    defs += (f'<clipPath id="f7-mc{seed}"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}"/></clipPath>'
             f'<filter id="f7-sand{seed}" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".22 .3" numOctaves="2" seed="{seed+3}"/>'
             '<feColorMatrix type="matrix" values="0 0 0 0 .62  0 0 0 0 .62  0 0 0 0 .62  1.6 0 0 0 -.45"/><feGaussianBlur stdDeviation=".6"/></filter>'
             f'<filter id="f7-hl{seed}" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".0005 .45" numOctaves="2" seed="{seed+5}"/>'
             '<feColorMatrix type="matrix" values="0 0 0 0 .7  0 0 0 0 .7  0 0 0 0 .7  2.4 0 0 0 -.9"/></filter>')
    out.append(lab(mx + 8, ply - 8, 'pleural line'))
    if not ptx:
        out.append(lab(mx + 8, my + 30, '"waves": static chest wall'))
        out.append(lab(mx + 8, my + mh - 16, '"sand": moving lung → SEASHORE SIGN'))
    else:
        out.append(lab(mx + 8, my + 30, 'chest wall'))
        out.append(lab(mx + 8, my + mh - 16, 'lines only → BARCODE / STRATOSPHERE'))
    out.append(f'<text x="{mx}" y="{my+mh+18}" class="s" style="fill:#8fa0aa;font-size:11px">time → (trace scrolls)</text>')
    verdict = ('Sliding present here → no pneumothorax at this point' if not ptx else
               'No sliding: suggests pneumothorax; a lung point confirms it')
    out.append(f'<text x="{x0+16}" y="{y0+h-14}" class="t" style="fill:{"#7fe3a8" if not ptx else "#ff8a92"};font-size:13px">{verdict}</text>')
    return ''.join(out)

b.append(panel(30, False, 21))
b.append(panel(630, True, 31))
defs += '''
<linearGradient id="f7-lung" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8a3aa"/><stop offset="1" stop-color="#c97c85"/></linearGradient>
<linearGradient id="f7-airg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9f1ff"/><stop offset="1" stop-color="#a9d8f5"/></linearGradient>
<radialGradient id="f7-bone" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#e2cfa8"/></radialGradient>
<marker id="f7-ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#1f7a4a"/></marker>
<marker id="f7-al" viewBox="0 0 10 10" refX="4" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M10 0 L0 5 L10 10 Z" fill="#1f7a4a"/></marker>
'''
b.append('<text x="30" y="848" class="s" style="font-size:11.5px">Accuracy in trauma (Cochrane 2020): chest ultrasound sensitivity 0.91, specificity 0.99; supine chest X-ray sensitivity 0.47.</text>')
svg = wrap(W, H, 'Lung sliding and pneumothorax: chest wall, B-mode and M-mode', css, ''.join(b), defs, credit=False)
save('fig7_lung_sliding_mmode', svg, W, H, t_png=1.0)
