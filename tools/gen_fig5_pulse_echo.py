"""Fig. 5 (animated): how an ultrasound image is made — pulse, echoes, A-mode, B-mode.

Isometric tissue block (skin, fat, muscle, liver, blood in Morison's pouch, kidney), a pulse travelling
down, echoes returning from each interface, the A-mode trace building, and the B-mode image filling in
line by line. Run from repo root:  python3 tools/gen_fig5_pulse_echo.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import Iso, wrap, save, shade, tbox
import us_render as U

W, H, T = 1040, 700, 6.0
I = Iso(46, 170, 330)
# layers: name, z_top, z_bottom, colour, grey level in B-mode, echo strength at top interface (0-1)
L = [('Skin', 6.0, 5.8, '#e8b49b', 225, .9),
     ('Subcutaneous fat', 5.8, 5.1, '#f2d68e', 55, .55),
     ('Muscle', 5.1, 4.5, '#c46462', 115, .5),
     ('Liver', 4.5, 2.4, '#8a3a33', 135, .45),
     ('Blood (Morison’s pouch)', 2.4, 2.0, '#4a0f16', 0, .9),
     ('Kidney', 2.0, 0.8, '#a9545c', 110, .8),
     ('Posterior tissues', 0.8, 0.0, '#d8b289', 175, .6)]
X0, X1, Y0, Y1 = 0, 7, 0, 3
b = []
# block faces with bands
for name, zt, zb, col, g, e in L:
    b.append(I.poly([(X0, Y1, zb), (X1, Y1, zb), (X1, Y1, zt), (X0, Y1, zt)], col))            # front (left) face
    b.append(I.poly([(X1, Y0, zb), (X1, Y1, zb), (X1, Y1, zt), (X1, Y0, zt)], shade(col, -.22)))  # right face
b.append(I.poly([(X0, Y0, 6), (X1, Y0, 6), (X1, Y1, 6), (X0, Y1, 6)], 'url(#f5-skin)'))  # top (skin)
import random; random.seed(3)
for k in range(46):  # fat lobules on the front face
    xx = random.uniform(.15, 6.85); zz = random.uniform(5.18, 5.72)
    X_, Y_ = I.p(xx, Y1, zz)
    b.append(f'<ellipse cx="{X_:.1f}" cy="{Y_:.1f}" rx="{random.uniform(4,8):.1f}" ry="{random.uniform(3,5):.1f}" fill="#f7e3a8" stroke="#d8b76a" stroke-width=".7" transform="rotate(30 {X_:.1f} {Y_:.1f})"/>')
for k in range(14):  # muscle fibres
    zz = 4.55 + k * .04
    b.append(f'<path d="{I.path([(0, Y1, zz), (7, Y1, zz)])}" stroke="#a84f4e" stroke-width=".8" opacity=".6"/>')
for k in range(60):  # liver lobular mottling
    xx = random.uniform(.2, 6.8); zz = random.uniform(2.5, 4.4)
    X_, Y_ = I.p(xx, Y1, zz)
    b.append(f'<circle cx="{X_:.1f}" cy="{Y_:.1f}" r="{random.uniform(1.5,3.5):.1f}" fill="#7a2f29" opacity=".55"/>')
# light gradient overlays on the two side faces
b.append(I.poly([(X0, Y1, 0), (X1, Y1, 0), (X1, Y1, 6), (X0, Y1, 6)], 'url(#f5-lightL)'))
b.append(I.poly([(X1, Y0, 0), (X1, Y1, 0), (X1, Y1, 6), (X1, Y0, 6)], 'url(#f5-lightR)'))
# subtle texture lines on liver front face
for k in range(9):
    xa = .4 + k * .75
    b.append(f'<path d="{I.path([(xa, Y1, 4.3), (xa + .35, Y1, 2.6)])}" stroke="#6f2b26" stroke-width="1" opacity=".35"/>')
# outline
b.append(f'<path d="{I.path([(X0,Y1,0),(X1,Y1,0),(X1,Y0,0),(X1,Y0,6),(X0,Y0,6),(X0,Y1,6)], True)}" fill="none" stroke="#5a3a32" stroke-width="1.2"/>')
b.append(f'<path d="{I.path([(X0,Y1,6),(X1,Y1,6),(X1,Y0,6)])} M{I.p(X1,Y1,6)[0]:.1f} {I.p(X1,Y1,6)[1]:.1f} L{I.p(X1,Y1,0)[0]:.1f} {I.p(X1,Y1,0)[1]:.1f}" fill="none" stroke="#5a3a32" stroke-width="1.2"/>')
# beam fan on the front face
PX = 3.5
fan = I.pts((PX - .25, Y1, 6), (PX + .25, Y1, 6), (PX + 1.3, Y1, 0), (PX - 1.3, Y1, 0))
b.append(f'<polygon points="{fan}" fill="#ffffff" opacity=".18"/>')
b.append(f'<path d="{I.path([(PX, Y1, 6), (PX, Y1, 0.05)])}" stroke="#ffffff" stroke-width="1" stroke-dasharray="3 4" opacity=".7"/>')
# probe (isometric box on top)
b.append(I.box(PX - .55, Y1 - .9, 6.0, 1.1, .9, .25, '#9aa7b1', '#7d8a94', '#6b7882'))
b.append(I.box(PX - .4, Y1 - .78, 6.25, .8, .66, 1.3, '#dfe5ea', '#c4ccd3', '#aeb8c0'))
b.append(I.box(PX - .22, Y1 - .6, 7.55, .44, .3, .5, '#3d4851', '#2d363d', '#242c32'))
cx, cy = I.p(PX, Y1 - .45, 8.05)
b.append(f'<path d="M{cx:.1f} {cy:.1f} C{cx-30:.1f} {cy-40:.1f} {cx-90:.1f} {cy-30:.1f} {cx-120:.1f} {cy-60:.1f}" stroke="#2d363d" stroke-width="5" fill="none" stroke-linecap="round"/>')

# pulse and echoes (SMIL)
tp, bp = I.p(PX, Y1, 6), I.p(PX, Y1, 0.05)
span = tp[1] - bp[1]
f_down = 0.2  # fraction of cycle to reach bottom
b.append(f'<g><ellipse rx="22" ry="5" fill="#fff6b0" stroke="#ffe14d" stroke-width="2">'
         f'<animateMotion path="M{tp[0]:.1f} {tp[1]:.1f} L{bp[0]:.1f} {bp[1]:.1f}" dur="{T}s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;{f_down};1" calcMode="linear"/>'
         f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{f_down};{f_down+.01};1" dur="{T}s" repeatCount="indefinite"/></ellipse></g>')
echo_t = []
for name, zt, zb, col, g, e in L:
    zi = zt
    ti = f_down * (6 - zi) / 5.95 if zi < 6 else 0.004
    ti = max(ti, .004); tb = min(2 * ti, .45)
    echo_t.append((name, zi, tb, e))
    ip = I.p(PX, Y1, zi)
    b.append(f'<g><path d="M-14 0 Q0 -7 14 0" stroke="#7fe3ff" stroke-width="{1.5+3*e:.1f}" fill="none" stroke-linecap="round">'
             f'<animateMotion path="M{ip[0]:.1f} {ip[1]:.1f} L{tp[0]:.1f} {tp[1]:.1f}" dur="{T}s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="0;{ti:.3f};{tb:.3f};1" calcMode="linear"/>'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{ti:.3f};{ti+.002:.3f};{tb:.3f};{tb+.002:.3f};1" dur="{T}s" repeatCount="indefinite"/></path></g>')
# layer labels (left side, leader to front face)
for i, (name, zt, zb, col, g, e) in enumerate(L):
    zm = (zt + zb) / 2
    ax, ay = I.p(0, Y1, zm)
    lx, ly = 30, 70 + i * 0  # unused
legend_y = 590
b.append('<text x="40" y="582" class="k">TISSUE LAYERS (FRONT FACE OF THE BLOCK)</text>')
for i, (name, zt, zb, col, g, e) in enumerate(L):
    cx_ = 40 + (i % 3) * 180; cy_ = 596 + (i // 3) * 22
    b.append(f'<rect x="{cx_}" y="{cy_}" width="14" height="14" rx="3" fill="{col}"/><text x="{cx_+20}" y="{cy_+12}" class="s">{name}</text>')
b.append(f'<text x="40" y="680" class="s">Speed of sound assumed 1540 m/s → depth = c × t / 2 (13 µs per cm, round trip).</text>')

# ---------- screen with B-mode
SX, SY, SW, SH = 600, 64, 410, 330
IX, IY, IW, IH = 622, 96, 366, 280
b.append(tbox(SX, SY, SW, SH, '#14181b', '#14181b', 14))
b.append(f'<text x="{SX+18}" y="{SY+22}" class="k" style="fill:#9fb0bb">B-MODE IMAGE: RIGHT UPPER QUADRANT</text>')
ucx, uay, ur0, ur1, ua = SX + SW/2 - 8, SY + 40, 20, 278, 40
udefs = U.common_defs('f5u', ucx, uay, ur1, seed=11) + U.reveal_defs('f5u', ucx, uay, ur1, ua, T, steps=30)
uclip, ubody = U.frame('f5u', ucx, uay, ur0, ur1, ua, U.ruq_content(ucx, uay, ur0, ur1, 'f5u'), reveal=True, depth_cm=16)
b.append(ubody)
# scan-line sweep indicator (rotating line)
b.append(f'<g><path d="M{ucx} {uay+ur0} L{ucx} {uay+ur1}" stroke="#7fe3ff" stroke-width="2" opacity=".85"/>'
         f'<animateTransform attributeName="transform" type="rotate" values="{ua} {ucx} {uay};{-ua} {ucx} {uay}" dur="{T}s" repeatCount="indefinite"/></g>')
def lab(x, y, t, anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="w" style="font-size:11px;paint-order:stroke;stroke:#000;stroke-width:3px">{t}</text>'
sc = (ur1 - ur0) / 300
b.append(lab(ucx - 60, uay + ur0 + 120*sc, 'liver'))
b.append(lab(ucx + 70*sc + 8, uay + ur0 + 255*sc, 'kidney'))
b.append(lab(ucx - 40, uay + ur0 + 186*sc, 'blood in Morison\u2019s pouch'))
b.append(lab(ucx - 128*sc, uay + ur0 + 232*sc, 'diaphragm', 'end'))
b.append(f'<text x="{SX+SW-14}" y="{SY+22}" text-anchor="end" class="s" style="fill:#8fa0aa;font-size:10.5px">cm · head on left</text>')

# ---------- A-mode panel
AX, AY_, AW, AH = 600, 410, 410, 150
b.append(tbox(AX, AY_, AW, AH, '#f6f8f9', '#d5dce1', 12))
b.append(f'<text x="{AX+16}" y="{AY_+22}" class="k">A-MODE: ECHO STRENGTH vs DEPTH (ONE SCAN LINE)</text>')
base_y = AY_ + AH - 26
b.append(f'<path d="M{AX+20} {base_y} H{AX+AW-16}" stroke="#56606a"/>')
b.append(f'<text x="{AX+AW-18}" y="{base_y+18}" text-anchor="end" class="s" style="font-size:11px">depth (time) →</text>')
for name, zi, tb, e in echo_t:
    xx = AX + 24 + (6 - zi) / 6 * (AW - 50)
    hh = 14 + 80 * e
    b.append(f'<path d="M{xx-5:.1f} {base_y} L{xx:.1f} {base_y-hh:.1f} L{xx+5:.1f} {base_y}" fill="#2a8aa8" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{tb:.3f};{tb+.01:.3f};1" dur="{T}s" repeatCount="indefinite"/></path>')
xb = AX + 24 + (6 - 2.2) / 6 * (AW - 50)
b.append(f'<text x="{AX+AW/2+20:.1f}" y="{AY_+44}" text-anchor="middle" class="s" style="font-size:11px">fluid walls echo strongly; nothing inside the fluid</text>')

# ---------- steps
steps = ['1  The probe sends a short pulse (a few cycles, 2–5 MHz for the abdomen).',
         '2  At each tissue boundary part of the pulse reflects back (an echo).',
         '3  Echo delay gives depth; echo strength gives brightness.',
         '4  Repeating along many lines builds the 2-D B-mode image.',
         '   Fluid has no internal reflectors, so blood appears black (anechoic).']
for i, s in enumerate(steps):
    b.append(f'<text x="600" y="{590 + i*20}" class="s" style="fill:#151a1e">{s}</text>')
b.append('<text x="40" y="34" class="h">How an ultrasound image is made</text>')

css = ''
defs = udefs + uclip + (f'<clipPath id="f5-reveal"><rect x="{IX}" y="{IY}" width="0" height="{IH}">'
        f'<animate attributeName="width" from="0" to="{IW}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>'
        '<linearGradient id="f5-skin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6d3c0"/><stop offset="1" stop-color="#e3ad94"/></linearGradient>'
        '<linearGradient id="f5-lightL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>'
        '<linearGradient id="f5-lightR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient>'
        '<filter id="f5-speckle" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4" result="n"/>'
        '<feColorMatrix in="n" type="matrix" values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  1.6 1.6 1.6 0 -1.6" result="g"/>'
        '<feComposite in="SourceGraphic" in2="g" operator="arithmetic" k1="1.0" k2="0.35" k3="0" k4="0" result="m"/>'
        '<feComposite in="m" in2="SourceGraphic" operator="in"/></filter>')
svg = wrap(W, H, 'How an ultrasound image is made: pulse, echoes, A-mode and B-mode', css, ''.join(b), defs)
save('fig5_pulse_echo_bmode', svg, W, H, t_png=5.8)
