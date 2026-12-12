"""Fig. 8 (animated): a robotic eFAST sequence in the trauma bay (isometric).

A collaborative arm on a mobile cart beside the trolley carries the probe to the six eFAST windows in
turn: pericardial, RUQ, LUQ, pelvis, right and left anterior chest. At each window it makes contact under
force control, sweeps, and the live (synthetic) image and checklist update. Concept illustration of the
project's Module A + B, not a description of an existing device.
Run:  python3 tools/gen_fig8_robotic_efast.py
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import Iso, wrap, save, tbox, shade
import us_render as U

W, H = 1300, 840
I = Iso(45, 250, 300)
b, defs = [], ''

# ---------------- timeline
WIN = [  # name, target (x,y,z) on body surface, US view key
    ('Pericardial (subxiphoid)', (3.05, 1.8, 3.52), 'card'),
    ('RUQ / Morison’s pouch', (3.55, 0.62, 3.12), 'ruq'),
    ('LUQ / perisplenic', (3.25, 2.6, 3.42), 'luq'),
    ('Pelvis (suprapubic)', (5.85, 1.8, 3.32), 'pel'),
    ('Right anterior chest', (2.0, 1.25, 3.56), 'lung'),
    ('Left anterior chest', (2.0, 2.35, 3.56), 'lung'),
]
MOVE, DWELL, HOMEP = 1.4, 2.2, 1.6
T = HOMEP + len(WIN) * (MOVE + DWELL) + MOVE
SH = (3.9, -1.75, 3.55)       # shoulder joint
L1, L2, PROBE = 2.65, 2.65, 0.95
HOME = (3.9, -0.4, 5.0)

def ik(target_wrist):
    sx, sy, sz = SH; tx, ty, tz = target_wrist
    dx, dy, dz = tx - sx, ty - sy, tz - sz
    d = math.hypot(dx, dy); r = math.hypot(d, dz)
    r = min(r, L1 + L2 - 1e-3)
    th = math.atan2(dz, d) + math.acos((L1*L1 + r*r - L2*L2) / (2 * L1 * r))
    ux, uy = (dx / d, dy / d) if d > 1e-6 else (1, 0)
    return (sx + L1 * math.cos(th) * ux, sy + L1 * math.cos(th) * uy, sz + L1 * math.sin(th))

poses, times = [], []
def add(t, wrist): times.append(t); poses.append(wrist)
t = 0
add(0, HOME); t = HOMEP; add(t, HOME)
dwell_spans = []
for name, (x, y, z), key in WIN:
    above = (x, y, z + PROBE + 0.7)
    contact = (x, y, z + PROBE)
    add(t + MOVE * .75, above)
    add(t + MOVE, contact)
    dwell_spans.append((t + MOVE, t + MOVE + DWELL))
    # small sweep (fan) during dwell
    add(t + MOVE + DWELL * .35, (x + .12, y, z + PROBE))
    add(t + MOVE + DWELL * .7, (x - .12, y, z + PROBE))
    add(t + MOVE + DWELL, (x, y, z + PROBE + .15))
    t += MOVE + DWELL
add(T, HOME)
kt = ';'.join(f'{tt / T:.4f}' for tt in times)

def arm_d(w):
    e = ik(w)
    S = I.p(*SH); E = I.p(*e); Wp = I.p(*w)
    return f'M{S[0]:.1f} {S[1]:.1f} L{E[0]:.1f} {E[1]:.1f} L{Wp[0]:.1f} {Wp[1]:.1f}', E, Wp

ds, Es, Ws = zip(*[arm_d(w) for w in poses])
vals_d = ';'.join(ds)
vals_tr = ';'.join(f'{w[0]:.1f} {w[1]:.1f}' for w in Ws)
vals_ex = ';'.join(f'{e[0]:.1f}' for e in Es); vals_ey = ';'.join(f'{e[1]:.1f}' for e in Es)

def onoff(a, bb, fade=.25):
    """opacity values/keyTimes: visible between a and bb seconds."""
    pts = [(0, 0), (max(a - fade, 0) / T, 0), (a / T, 1), (bb / T, 1), (min(bb + fade, T) / T, 0), (1, 0)]
    return ';'.join(f'{v}' for _, v in pts), ';'.join(f'{k:.4f}' for k, _ in pts)

# ---------------- floor and trolley
floor = I.pts((-1, -3.6, 0), (12.6, -3.6, 0), (12.6, 4.4, 0), (-1, 4.4, 0))
b.append(f'<polygon points="{floor}" fill="url(#f8-floor)"/>')
for gx in range(-1, 13):
    b.append(f'<path d="{I.path([(gx, -3.6, 0), (gx, 4.4, 0)])}" stroke="#e3e9ed" stroke-width="1"/>')
for gy in range(-3, 5):
    b.append(f'<path d="{I.path([(-1, gy, 0), (12.6, gy, 0)])}" stroke="#e3e9ed" stroke-width="1"/>')
# shadows
b.append(f'<polygon points="{I.pts((0.3,0.3,0),(12.3,0.3,0),(12.3,3.9,0),(0.3,3.9,0))}" fill="#000" opacity=".08" filter="url(#f8-blur)"/>')
b.append(f'<polygon points="{I.pts((2.4,-2.9,0),(5.4,-2.9,0),(5.4,-0.7,0),(2.4,-0.7,0))}" fill="#000" opacity=".12" filter="url(#f8-blur)"/>')

# robot cart (behind trolley: far side) — draw first
b.append(I.box(2.6, -2.7, 0.25, 2.6, 1.9, 1.55, '#eef2f5', '#d4dce2', '#bcc7cf', stroke='#9aa8b2'))
for wx, wy in [(2.8, -2.6), (5.0, -2.6), (2.8, -0.9), (5.0, -0.9)]:
    X_, Y_ = I.p(wx, wy, 0.12)
    b.append(f'<ellipse cx="{X_:.1f}" cy="{Y_:.1f}" rx="9" ry="6" fill="#2c3338"/>')
X_, Y_ = I.p(5.2, -1.9, 1.3)
b.append(f'<rect x="{X_-2:.1f}" y="{Y_-22:.1f}" width="34" height="22" rx="3" fill="#1d2328" transform="skewY(-30) translate(0 {X_*0.577:.1f})" opacity="0"/>')
# column
cxp, cyp = I.p(3.9, -1.75, 1.8); _, ctop = I.p(3.9, -1.75, SH[2])
b.append(f'<rect x="{cxp-15:.1f}" y="{ctop:.1f}" width="30" height="{cyp-ctop:.1f}" fill="url(#f8-metal)"/>')
b.append(f'<ellipse cx="{cxp:.1f}" cy="{cyp:.1f}" rx="15" ry="7" fill="#b9c4cc"/>')

# trolley frame
for lx, ly in [(0.6, 0.4), (11.4, 0.4), (0.6, 3.2), (11.4, 3.2)]:
    a_, b_ = I.p(lx, ly, 0.25), I.p(lx, ly, 2.25)
    b.append(f'<path d="M{a_[0]:.1f} {a_[1]:.1f} L{b_[0]:.1f} {b_[1]:.1f}" stroke="#7b8790" stroke-width="6"/>')
    w_ = I.p(lx, ly, 0.12)
    b.append(f'<ellipse cx="{w_[0]:.1f}" cy="{w_[1]:.1f}" rx="10" ry="6.5" fill="#2c3338"/>')
b.append(I.box(0.2, 0.0, 2.05, 11.8, 3.6, 0.22, '#aab6bf', '#8f9ca6', '#7f8c96'))
b.append(I.box(0.3, 0.1, 2.27, 11.6, 3.4, 0.33, '#3f5f7a', '#2f4a61', '#263d50'))
b.append(I.poly([(0.3, 0.1, 2.6), (11.9, 0.1, 2.6), (11.9, 3.5, 2.6), (0.3, 3.5, 2.6)], 'url(#f8-matt)'))

# ---------------- patient (supine, head at x small; patient's right = far side y small)
CY = 1.8
def wprof(x):
    pts = [(0.95, .28), (1.25, .55), (1.5, 1.02), (2.2, .98), (3.4, .9), (4.5, .8), (5.3, .86), (5.9, .95), (6.5, .92)]
    for (x0, w0), (x1, w1) in zip(pts, pts[1:]):
        if x0 <= x <= x1: return w0 + (w1 - w0) * (x - x0) / (x1 - x0)
    return pts[-1][1]
def zprof(x):
    pts = [(0.95, 3.05), (1.3, 3.15), (1.6, 3.48), (2.6, 3.58), (3.6, 3.5), (4.6, 3.42), (5.5, 3.38), (6.5, 3.3)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if x0 <= x <= x1: return z0 + (z1 - z0) * (x - x0) / (x1 - x0)
    return pts[-1][1]
xs = [0.95 + i * 0.05 for i in range(int((6.5 - .95) / .05) + 1)]
# far arm (patient's right)
def arm(side):
    yy = CY + side * 1.22
    a_, c_ = I.p(1.6, yy, 3.0), I.p(5.6, yy + side * .1, 2.85)
    return (f'<path d="M{a_[0]:.1f} {a_[1]:.1f} L{c_[0]:.1f} {c_[1]:.1f}" stroke="#a86f56" stroke-width="25" stroke-linecap="round"/>'
            f'<path d="M{a_[0]:.1f} {a_[1]-3:.1f} L{c_[0]:.1f} {c_[1]-3:.1f}" stroke="url(#f8-skinL)" stroke-width="19" stroke-linecap="round"/>')
b.append(arm(-1))
# head (blank, no facial features) and neck
hx, hy = I.p(0.55, CY, 3.05)
b.append(f'<ellipse cx="{hx+4:.1f}" cy="{hy+18:.1f}" rx="30" ry="14" fill="#000" opacity=".18" filter="url(#f8-blur)"/>')
pw = I.p(0.55, CY, 2.62)
b.append(f'<ellipse cx="{pw[0]:.1f}" cy="{pw[1]:.1f}" rx="44" ry="22" fill="#f4f7f9" stroke="#d5dce1"/>')
b.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="21" fill="url(#f8-head)"/>')
# torso: near side wall then top surface
side = [I.p(x, CY + wprof(x), zprof(x)) for x in xs] + [I.p(x, CY + wprof(x), 2.62) for x in reversed(xs)]
b.append(f'<polygon points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in side)}" fill="url(#f8-skinS)"/>')
top = [I.p(x, CY - wprof(x), zprof(x) - .18) for x in xs] + [I.p(x, CY + wprof(x), zprof(x)) for x in reversed(xs)]
b.append(f'<polygon points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in top)}" fill="url(#f8-skinT)"/>')
# subtle anatomy cues on the torso surface: clavicles, costal margins, sternum, umbilicus
def surf(x, yo): return I.p(x, CY + yo, zprof(x) + .01)
for sgn in (-1, 1):
    pts = [surf(1.55, sgn * .15), surf(1.5, sgn * .5), surf(1.45, sgn * .85)]
    b.append(f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} Q{pts[1][0]:.1f} {pts[1][1]:.1f} {pts[2][0]:.1f} {pts[2][1]:.1f}" stroke="#b77d63" stroke-width="2" fill="none" opacity=".7"/>')
    pts = [surf(2.95, 0), surf(3.4, sgn * .45), surf(3.9, sgn * .8)]
    b.append(f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} Q{pts[1][0]:.1f} {pts[1][1]:.1f} {pts[2][0]:.1f} {pts[2][1]:.1f}" stroke="#b77d63" stroke-width="2" fill="none" opacity=".6"/>')
s1, s2 = surf(1.6, 0), surf(2.95, 0)
b.append(f'<path d="M{s1[0]:.1f} {s1[1]:.1f} L{s2[0]:.1f} {s2[1]:.1f}" stroke="#c48d72" stroke-width="2.5" opacity=".5"/>')
u_ = surf(4.75, 0)
b.append(f'<ellipse cx="{u_[0]:.1f}" cy="{u_[1]:.1f}" rx="4" ry="2.6" fill="#9c6650"/>')
for xx in (1.9, 2.6):  # highlight
    pa, pb = surf(xx, -.6), surf(xx + 2.4, -.5)
b.append(f'<path d="M{surf(1.8,-.3)[0]:.1f} {surf(1.8,-.3)[1]:.1f} L{surf(5.2,-.25)[0]:.1f} {surf(5.2,-.25)[1]:.1f}" stroke="#fff" stroke-width="10" opacity=".12" stroke-linecap="round"/>')
# drape over pelvis and legs
dx0, dx1 = 5.35, 11.7
def dz(x): return 3.28 - (x - dx0) * 0.06
dtop = [I.p(x, CY - 1.3, dz(x) - .25) for x in (dx0, dx1)] + [I.p(x, CY + 1.3, dz(x)) for x in (dx1, dx0)]
dside = [I.p(dx0, CY + 1.3, dz(dx0)), I.p(dx1, CY + 1.3, dz(dx1)), I.p(dx1, CY + 1.5, 2.3), I.p(dx0, CY + 1.5, 2.3)]
b.append(f'<polygon points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in dside)}" fill="#9fc0d3"/>')
b.append(f'<polygon points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in dtop)}" fill="url(#f8-drape)"/>')
for fx in (6.6, 7.9, 9.3, 10.6):
    p1, p2 = I.p(fx, CY - 1.2, dz(fx) - .2), I.p(fx + .5, CY + 1.25, dz(fx + .5))
    b.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f} Q{(p1[0]+p2[0])/2+10:.1f} {(p1[1]+p2[1])/2:.1f} {p2[0]:.1f} {p2[1]:.1f}" stroke="#9fbccc" stroke-width="2" fill="none"/>')
b.append(arm(1))
# window markers on the body + contact rings (active during dwell)
for i, ((name, tgt, key), (a, bb)) in enumerate(zip(WIN, dwell_spans)):
    X_, Y_ = I.p(*tgt)
    b.append(f'<ellipse cx="{X_:.1f}" cy="{Y_:.1f}" rx="9" ry="5.2" fill="none" stroke="#2a8aa8" stroke-width="2" stroke-dasharray="3 2"/>')
    v, k = onoff(a, bb)
    b.append(f'<ellipse cx="{X_:.1f}" cy="{Y_:.1f}" rx="20" ry="11" fill="#3fb6d8" opacity="0"><animate attributeName="opacity" values="{v.replace("1", ".35")}" keyTimes="{k}" dur="{T}s" repeatCount="indefinite"/></ellipse>')
    b.append(f'<text x="{X_+12:.1f}" y="{Y_-8:.1f}" class="w" style="font-size:11px;paint-order:stroke;stroke:#1d5a6e;stroke-width:3px">{i+1}</text>')

# ---------------- robot arm (animated)
S = I.p(*SH)
b.append(f'<circle cx="{S[0]:.1f}" cy="{S[1]:.1f}" r="19" fill="url(#f8-joint)" stroke="#8b98a2"/>')
b.append(f'<path d="{ds[0]}" stroke="#6f7c86" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round">'
         f'<animate attributeName="d" values="{vals_d}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".45 0 .55 1"]*(len(times)-1))}"/></path>')
b.append(f'<path d="{ds[0]}" stroke="url(#f8-arm)" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round">'
         f'<animate attributeName="d" values="{vals_d}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".45 0 .55 1"]*(len(times)-1))}"/></path>')
b.append(f'<circle r="15" cx="{Es[0][0]:.1f}" cy="{Es[0][1]:.1f}" fill="url(#f8-joint)" stroke="#8b98a2">'
         f'<animate attributeName="cx" values="{vals_ex}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".45 0 .55 1"]*(len(times)-1))}"/>'
         f'<animate attributeName="cy" values="{vals_ey}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".45 0 .55 1"]*(len(times)-1))}"/></circle>')
b.append(f'<circle r="15" cx="{S[0]:.1f}" cy="{S[1]:.1f}" fill="url(#f8-joint)" stroke="#8b98a2"/>')
# wrist + force sensor + probe (translated with wrist)
pl = PROBE * I.S
probe = (f'<circle r="12" fill="url(#f8-joint)" stroke="#8b98a2"/>'
         f'<rect x="-11" y="2" width="22" height="9" rx="2" fill="#2a8aa8"/>'            # force/torque sensor
         f'<path d="M-8 11 L8 11 L10 {pl-8:.1f} Q0 {pl+2:.1f} -10 {pl-8:.1f} Z" fill="url(#f8-probe)" stroke="#8a96a0"/>'
         f'<path d="M-9 {pl-9:.1f} Q0 {pl+3:.1f} 9 {pl-9:.1f}" stroke="#2d363d" stroke-width="3" fill="none"/>')
b.append(f'<g transform="translate({Ws[0][0]:.1f} {Ws[0][1]:.1f})"><animateTransform attributeName="transform" type="translate" values="{vals_tr}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite" calcMode="spline" keySplines="{";".join([".45 0 .55 1"]*(len(times)-1))}"/>{probe}</g>')
# cart screen + e-stop
X_, Y_ = I.p(5.0, -2.4, 1.8)
b.append(f'<g transform="translate({X_:.1f} {Y_-8:.1f})"><circle cx="0" cy="0" r="11" fill="#ffd400" stroke="#7a6a00"/><circle cx="0" cy="0" r="7" fill="#d0111f"/></g>')
b.append(f'<text x="{X_+16:.1f}" y="{Y_-4:.1f}" class="s" style="font-size:11px">emergency stop</text>')

# labels
def lab(x, y, tx, ty, t, sub='', anchor='start'):
    dx = 6 if anchor == 'start' else -6
    return (f'<path d="M{x:.1f} {y:.1f} L{tx:.1f} {ty:.1f}" stroke="#56606a"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#56606a"/>'
            f'<text x="{tx+dx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" class="t" style="font-size:13px">{t}</text>'
            + (f'<text x="{tx+dx:.1f}" y="{ty+15:.1f}" text-anchor="{anchor}" class="s" style="font-size:11.5px">{sub}</text>' if sub else ''))
c_ = I.p(4.3, -1.6, 1.0)
b.append(lab(c_[0], c_[1], c_[0] + 170, c_[1] + 20, 'Mobile robot cart', 'collaborative arm; force/torque sensor at wrist'))
m_ = I.p(9.5, 3.5, 2.4)
b.append(lab(m_[0], m_[1], m_[0] - 30, m_[1] + 60, 'Trauma trolley', 'patient supine; team keeps access to airway and limbs', 'end'))
cam = I.p(3.2, 1.8, 6.6)
b.append(f'<g><rect x="{cam[0]-22:.1f}" y="{cam[1]-8:.1f}" width="44" height="14" rx="4" fill="#2d363d"/><circle cx="{cam[0]-8:.1f}" cy="{cam[1]-1:.1f}" r="4" fill="#3fb6d8"/><circle cx="{cam[0]+8:.1f}" cy="{cam[1]-1:.1f}" r="4" fill="#3fb6d8"/></g>')
cam2 = I.p(3.2, 1.8, 3.6)
b.append(f'<polygon points="{cam[0]:.1f},{cam[1]+6:.1f} {cam2[0]-120:.1f},{cam2[1]:.1f} {cam2[0]+120:.1f},{cam2[1]+30:.1f}" fill="#3fb6d8" opacity=".07"/>')
b.append(f'<text x="{cam[0]+30:.1f}" y="{cam[1]+3:.1f}" class="t" style="font-size:13px">Depth camera</text><text x="{cam[0]+30:.1f}" y="{cam[1]+18:.1f}" class="s" style="font-size:11.5px">finds landmarks, plans the six windows</text>')

# ---------------- right panel: checklist + live image + force
PX, PY = 900, 92
b.append(tbox(PX, PY, 380, 300, '#14181b', '#14181b', 14))
b.append(f'<text x="{PX+16}" y="{PY+24}" class="k" style="fill:#cfd8de">LIVE IMAGE (SYNTHETIC)</text>')
ucx, uay, ur0, ur1, ua = PX + 190, PY + 36, 16, 250, 40
views = {'card': U.cardiac_content, 'ruq': U.ruq_content, 'luq': U.luq_content, 'pel': U.pelvis_content}
for i, ((name, tgt, key), (a, bb)) in enumerate(zip(WIN, dwell_spans)):
    pf = f'f8u{i}'
    if key == 'lung':
        c, _ = U.lung_content(ucx, uay, ur0 + 40, ur1, pf, sliding=False, a=ua - 10)
        dd = U.common_defs(pf, ucx, uay, ur1, seed=40 + i)
        clip, body = U.frame(pf, ucx, uay, ur0 + 40, ur1, ua - 10, c, depth_cm=10)
    else:
        kw = {} if key == 'card' else {'fluid': False}
        c = views[key](ucx, uay, ur0, ur1, pf, **kw)
        dd = U.common_defs(pf, ucx, uay, ur1, seed=40 + i)
        clip, body = U.frame(pf, ucx, uay, ur0, ur1, ua, c, depth_cm=16)
    defs += dd + clip
    v, k = onoff(a, bb, .2)
    b.append(f'<g opacity="0"><animate attributeName="opacity" values="{v}" keyTimes="{k}" dur="{T}s" repeatCount="indefinite"/>{body}'
             f'<text x="{PX+16}" y="{PY+50}" class="w" style="font-size:12px">{i+1}. {name}</text></g>')
# idle message
idle_v = ';'.join(['1', '1', '0', '0', '1', '1'])
first, last = dwell_spans[0][0], dwell_spans[-1][1]
b.append(f'<text x="{PX+190}" y="{PY+170}" text-anchor="middle" class="s" style="fill:#8fa0aa" opacity="1">'
         f'<animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="0;{(first-.3)/T:.4f};{first/T:.4f};{last/T:.4f};{(last+.3)/T:.4f};1" dur="{T}s" repeatCount="indefinite"/>'
         'moving to window… (no image)</text>')
b.append(f'<text x="{PX+16}" y="{PY+290}" class="s" style="fill:#8fa0aa;font-size:11px">no fluid shown in this example (negative scan)</text>')

# checklist
CY0 = PY + 322
b.append(tbox(PX, CY0, 380, 238, '#f6f8f9', '#d5dce1', 12))
b.append(f'<text x="{PX+16}" y="{CY0+24}" class="k">SEQUENCE · CLINICIAN APPROVES EACH WINDOW</text>')
for i, ((name, tgt, key), (a, bb)) in enumerate(zip(WIN, dwell_spans)):
    yy = CY0 + 52 + i * 30
    b.append(f'<circle cx="{PX+28}" cy="{yy-4}" r="10" fill="#e3e9ed" stroke="#b7c3cb"/>')
    # active highlight
    v, k = onoff(a - MOVE, bb, .1)
    b.append(f'<rect x="{PX+8}" y="{yy-20}" width="364" height="28" rx="6" fill="#3fb6d8" opacity="0"><animate attributeName="opacity" values="{v.replace("1", ".18")}" keyTimes="{k}" dur="{T}s" repeatCount="indefinite"/></rect>')
    # tick after dwell end
    pts = f'0;0;1;1;0'
    ktk = f'0;{bb/T:.4f};{(bb+.15)/T:.4f};{(T-.4)/T:.4f};1'
    b.append(f'<path d="M{PX+22} {yy-4} l4 5 l9 -10" stroke="#1f7a4a" stroke-width="3" fill="none" opacity="0"><animate attributeName="opacity" values="{pts}" keyTimes="{ktk}" dur="{T}s" repeatCount="indefinite"/></path>')
    b.append(f'<text x="{PX+46}" y="{yy}" class="t" style="font-size:13px">{i+1}. {name}</text>')

# force gauge
FY = CY0 + 252
b.append(tbox(PX, FY, 380, 96, '#f6f8f9', '#d5dce1', 12))
b.append(f'<text x="{PX+16}" y="{FY+24}" class="k">PROBE CONTACT FORCE (ILLUSTRATIVE)</text>')
b.append(f'<rect x="{PX+16}" y="{FY+40}" width="348" height="16" rx="8" fill="#e3e9ed"/>')
b.append(f'<rect x="{PX+16+348*.72:.1f}" y="{FY+34}" width="3" height="28" fill="#d0111f"/><text x="{PX+16+348*.72+6:.1f}" y="{FY+78}" class="s" style="font-size:11px">hard limit</text>')
fv, fk = [], []
for tt, w in zip(times, poses):
    incontact = any(a - .01 <= tt <= bb + .01 for a, bb in dwell_spans) and w != HOME
    fv.append(f'{(348*.5 if incontact else 4):.1f}'); fk.append(f'{tt/T:.4f}')
b.append(f'<rect x="{PX+16}" y="{FY+40}" width="4" height="16" rx="8" fill="#2a8aa8"><animate attributeName="width" values="{";".join(fv)}" keyTimes="{";".join(fk)}" dur="{T}s" repeatCount="indefinite"/></rect>')
b.append(f'<text x="{PX+16}" y="{FY+78}" class="s" style="font-size:11px">target band held by force control</text>')

b.append('<text x="30" y="38" class="h">Robotic eFAST: one probe, six windows (concept)</text>')
b.append('<text x="30" y="60" class="s">Supervised autonomy: the camera plans the windows, the arm places the probe under force control, the AI reads each clip, the clinician approves and can stop at any time.</text>')

css = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
defs += '''
<filter id="f8-blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
<linearGradient id="f8-floor" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6f8fa"/><stop offset="1" stop-color="#e9eef2"/></linearGradient>
<linearGradient id="f8-matt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d81a0"/><stop offset="1" stop-color="#3f6280"/></linearGradient>
<linearGradient id="f8-skinT" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#f1c4a8"/><stop offset=".6" stop-color="#e0a888"/><stop offset="1" stop-color="#c98d6e"/></linearGradient>
<linearGradient id="f8-skinS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98d6e"/><stop offset="1" stop-color="#9e664c"/></linearGradient>
<linearGradient id="f8-skinL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eab89b"/><stop offset="1" stop-color="#c58a6c"/></linearGradient>
<radialGradient id="f8-head" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#5a6670"/><stop offset=".7" stop-color="#2d363d"/><stop offset="1" stop-color="#1b2126"/></radialGradient>
<linearGradient id="f8-drape" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8eaf3"/><stop offset="1" stop-color="#b6d2e1"/></linearGradient>
<linearGradient id="f8-metal" x1="0" x2="1"><stop offset="0" stop-color="#c9d2d8"/><stop offset=".45" stop-color="#f4f7f9"/><stop offset="1" stop-color="#a9b5bd"/></linearGradient>
<linearGradient id="f8-arm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cdd5db"/></linearGradient>
<radialGradient id="f8-joint" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#aeb9c1"/></radialGradient>
<linearGradient id="f8-probe" x1="0" x2="1"><stop offset="0" stop-color="#cfd6dc"/><stop offset=".5" stop-color="#f6f8fa"/><stop offset="1" stop-color="#aab5bd"/></linearGradient>
'''
svg = wrap(W, H, 'Robotic eFAST concept: a robot arm carries the probe through six windows', css, ''.join(b), defs)
save('fig8_robotic_efast_sequence', svg, W, H, t_png=dwell_spans[1][0] + 1.0)
print('loop', round(T, 1), 's')
