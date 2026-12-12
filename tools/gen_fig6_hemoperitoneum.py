"""Fig. 6 (animated): where blood goes — splenic bleed filling the peritoneal recesses, with the
three abdominal eFAST windows filling in step.

Left: an oblique 3-D coronal cut-away of the abdomen (supine patient seen from the front; patient's right
on the viewer's left). Blood from a splenic laceration fills the left subphrenic space, the splenorenal
recess, the left paracolic gutter, the pelvis, the right gutter and finally Morison's pouch.
Right: synthetic LUQ, pelvic and RUQ ultrasound windows; the black fluid stripe in each grows in step.
Volumes are illustrative. Run:  python3 tools/gen_fig6_hemoperitoneum.py
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import wrap, save, tbox, callout, shade
import us_render as U

W, H, T = 1400, 780, 16.0
DX, DY = 46, -27  # oblique depth offset of the slab
CXB = 410         # body centre x

# ---------- timing (fractions of the loop)
POOLS = {'sub': (.03, .18), 'sr': (.10, .28), 'lg': (.18, .36), 'pel': (.30, .52), 'rg': (.44, .60), 'mor': (.52, .74)}
HOLD, END = .90, .97

def kf(name, a, b):
    return (f'@keyframes {name}{{0%{{transform:scale(0);opacity:0}}{a*100:.1f}%{{transform:scale(0.05);opacity:1}}'
            f'{b*100:.1f}%{{transform:scale(1);opacity:1}}{HOLD*100:.1f}%{{transform:scale(1);opacity:1}}'
            f'{END*100:.1f}%{{transform:scale(1);opacity:0}}100%{{transform:scale(0);opacity:0}}}}')

css = ''
for k, (a, b) in POOLS.items():
    css += kf('f6-' + k, a, b) + f'.f6-{k}{{animation:f6-{k} {T}s linear infinite;transform-box:fill-box;transform-origin:var(--o,center)}}'
css += f'.f6-flow{{stroke-dasharray:10 12;animation:f6-dash 1.2s linear infinite}}@keyframes f6-dash{{to{{stroke-dashoffset:-22}}}}'
css += f'.f6-src{{animation:f6-src 1.1s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes f6-src{{0%,100%{{transform:scale(.8);opacity:.7}}50%{{transform:scale(1.25);opacity:1}}}}'
# counter phases
phases = [(0, .2, '≈ 100 mL', 'Usually not visible on FAST'),
          (.2, .4, '≈ 300 mL', 'Experts may see it (liver tip, pelvis)'),
          (.4, .62, '≈ 600 mL', 'Mean volume first seen in Morison’s pouch: 619 mL (one study)'),
          (.62, HOLD, '≈ 1,000 mL', 'Detection sensitivity ≈ 97% at 1 L (same study)')]
for i, (a, b, _, _) in enumerate(phases):
    css += (f'@keyframes f6-ph{i}{{0%{{opacity:0}}{a*100:.1f}%{{opacity:0}}{a*100+.5:.1f}%{{opacity:1}}{b*100:.1f}%{{opacity:1}}{b*100+.5:.1f}%{{opacity:0}}100%{{opacity:0}}}}'
            f'.f6-ph{i}{{animation:f6-ph{i} {T}s linear infinite;opacity:0}}')
css += '@media (prefers-reduced-motion:reduce){[class^="f6-"]{animation:none!important;opacity:1!important;transform:none!important}}'

b = []
b.append('<text x="30" y="38" class="h">Where blood goes: a splenic bleed filling the peritoneal recesses</text>')
b.append('<text x="30" y="60" class="s">Supine patient seen from the front, coronal cut-away. Patient’s right is on your left. Blood follows gravity and the peritoneal attachments.</text>')

# ---------- torso slab (oblique extrusion)
OUT = ('M{x0} 205 Q{x1} 108 {xc} 112 Q{x2} 108 {x3} 205 L{x4} 490 Q{x5} 612 {x6} 652 L{x7} 652 Q{x8} 612 {x9} 490 Z')
def outline(dx=0, dy=0):
    xs = dict(x0=CXB-245, x1=CXB-225, xc=CXB, x2=CXB+225, x3=CXB+245, x4=CXB+232, x5=CXB+200, x6=CXB+120, x7=CXB-120, x8=CXB-200, x9=CXB-232)
    p = OUT.format(**xs)
    return f'<path d="{p}" transform="translate({dx} {dy})"'
N = 12
for i in range(N, 0, -1):
    f = i / N
    col = shade('#d8a48f', -.25 + .15 * (1 - f))
    b.append(outline(DX * f, DY * f) + f' fill="{col}"/>')
b.append(outline(DX, DY) + ' fill="#e9c1ad" stroke="#b58571" stroke-width="1"/>')
b.append(outline() + ' fill="url(#f6-cav)" stroke="#8e5a4a" stroke-width="1.6"/>')
# cut skin/fat/muscle rim (shows section through body wall)
b.append(outline() + ' fill="none" stroke="#f1d08e" stroke-width="9" opacity=".9"/>')
b.append(outline() + ' fill="none" stroke="#c46462" stroke-width="3" opacity=".75"/>')

def org(d, fill, extra='', shadow=True):
    sh = f'<path d="{d}" fill="#000" opacity=".22" transform="translate(5 6)" filter="url(#f6-blur)"/>' if shadow else ''
    return sh + f'<path d="{d}" fill="{fill}" {extra}/>'

# posterior structures: spine, psoas, great vessels
for k in range(8):
    y = 250 + k * 40
    b.append(f'<rect x="{CXB-24}" y="{y}" width="48" height="32" rx="7" fill="url(#f6-bone)" stroke="#bfae8f"/>')
    b.append(f'<rect x="{CXB-20}" y="{y+32}" width="40" height="8" rx="3" fill="#a9c3d1"/>')
b.append(org(f'M{CXB-30} 270 Q{CXB-70} 420 {CXB-95} 560 L{CXB-60} 565 Q{CXB-40} 420 {CXB-26} 270 Z', 'url(#f6-mus)'))
b.append(org(f'M{CXB+30} 270 Q{CXB+70} 420 {CXB+95} 560 L{CXB+60} 565 Q{CXB+40} 420 {CXB+26} 270 Z', 'url(#f6-mus)'))
b.append(f'<path d="M{CXB+14} 170 L{CXB+14} 520 Q{CXB+14} 535 {CXB+40} 560" stroke="#b81f2c" stroke-width="13" fill="none" stroke-linecap="round"/>'
         f'<path d="M{CXB+11} 170 L{CXB+11} 520" stroke="#ff8f98" stroke-width="3" opacity=".7"/>')
b.append(f'<path d="M{CXB-16} 160 L{CXB-16} 520 Q{CXB-16} 535 {CXB-42} 560" stroke="#3a5aa8" stroke-width="15" fill="none" stroke-linecap="round"/>'
         f'<path d="M{CXB-19} 160 L{CXB-19} 520" stroke="#9db4ec" stroke-width="3" opacity=".6"/>')
# kidneys (patient right = viewer left, sits lower)
def kidney(cx, cy, flip):
    sgn = -1 if flip else 1
    d = (f'M{cx} {cy-62} Q{cx+sgn*44} {cy-60} {cx+sgn*42} {cy} Q{cx+sgn*44} {cy+60} {cx} {cy+62} '
         f'Q{cx-sgn*30} {cy+55} {cx-sgn*28} {cy+18} Q{cx-sgn*14} {cy} {cx-sgn*28} {cy-18} Q{cx-sgn*30} {cy-55} {cx} {cy-62} Z')
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="58" ry="78" fill="#f5e2a6" opacity=".85"/>' + org(d, 'url(#f6-kid)', 'stroke="#6b2430" stroke-width="1"')
)
b.append(kidney(CXB - 150, 345, True))   # right kidney
b.append(kidney(CXB + 150, 315, False))  # left kidney
# colon (ascending on viewer left, descending on viewer right)
def colon(x, y0, y1):
    out = f'<path d="M{x} {y0} L{x} {y1}" stroke="#c98f72" stroke-width="30" stroke-linecap="round"/>'
    out += f'<path d="M{x-6} {y0} L{x-6} {y1}" stroke="#e3b394" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
    for y in range(y0 + 10, y1, 22):
        out += f'<path d="M{x-15} {y} Q{x} {y+5} {x+15} {y}" stroke="#9c6a55" stroke-width="2" fill="none"/>'
    return out
b.append(colon(CXB - 196, 380, 520))
b.append(colon(CXB + 196, 300, 520))
# bladder + rectum
b.append(org(f'M{CXB-30} 640 Q{CXB} 650 {CXB+30} 640 L{CXB+26} 560 Q{CXB} 552 {CXB-26} 560 Z', '#a5735e'))
b.append(org(f'M{CXB-62} 582 Q{CXB-60} 538 {CXB} 534 Q{CXB+60} 538 {CXB+62} 582 Q{CXB+50} 622 {CXB} 626 Q{CXB-50} 622 {CXB-62} 582 Z',
             'url(#f6-blad)', 'stroke="#c9a65a" stroke-width="1.5"'))
# liver (viewer left, top) and gallbladder
LIV = (f'M{CXB-238} 212 Q{CXB-222} 118 {CXB-40} 118 Q{CXB+40} 122 {CXB+70} 150 Q{CXB+40} 182 {CXB-30} 198 '
       f'Q{CXB-90} 214 {CXB-120} 262 Q{CXB-150} 285 {CXB-200} 300 Q{CXB-236} 280 {CXB-238} 212 Z')
b.append(org(LIV, 'url(#f6-liv)', 'stroke="#5a1b15" stroke-width="1.2"'))
b.append(f'<path d="M{CXB-180} 150 Q{CXB-120} 140 {CXB-60} 152" stroke="#ffffff" stroke-width="5" opacity=".18" fill="none" stroke-linecap="round"/>')
b.append(f'<ellipse cx="{CXB-95}" cy="{238}" rx="20" ry="11" transform="rotate(-25 {CXB-95} 238)" fill="url(#f6-gb)"/>')
# spleen (viewer right, top)
SPL = f'M{CXB+150} 150 Q{CXB+218} 132 {CXB+232} 196 Q{CXB+232} 250 {CXB+190} 262 Q{CXB+150} 250 {CXB+140} 212 Q{CXB+132} 175 {CXB+150} 150 Z'
b.append(org(SPL, 'url(#f6-spl)', 'stroke="#3b1426" stroke-width="1.2"'))
# stomach (translucent, centre-right)
b.append(org(f'M{CXB+60} 150 Q{CXB+130} 140 {CXB+138} 200 Q{CXB+130} 250 {CXB+60} 240 Q{CXB+30} 220 {CXB+40} 180 Z', '#e9b7a7', 'opacity=".9" stroke="#c88f7c"'))

# ---------- blood pools (dark red, glossy), each with its own animation class
BLOOD = 'url(#f6-blood)'
pools = {
    'sub': (f'M{CXB+140} 160 Q{CXB+170} 116 {CXB+238} 168 L{CXB+243} 205 Q{CXB+232} 160 {CXB+190} 140 Q{CXB+160} 136 {CXB+140} 160 Z', '50% 100%'),
    'sr':  (f'M{CXB+150} 252 Q{CXB+190} 270 {CXB+225} 252 Q{CXB+205} 240 {CXB+150} 252 Z M{CXB+175} 262 Q{CXB+195} 245 {CXB+228} 250 L{CXB+222} 268 Q{CXB+200} 270 {CXB+175} 262 Z', '50% 0%'),
    'lg':  (f'M{CXB+214} 300 L{CXB+226} 300 L{CXB+228} 520 Q{CXB+220} 540 {CXB+212} 520 Z', '50% 0%'),
    'pel': (f'M{CXB-70} 560 Q{CXB-72} 520 {CXB} 518 Q{CXB+72} 520 {CXB+70} 560 Q{CXB+64} 532 {CXB} 530 Q{CXB-64} 532 {CXB-70} 560 Z', '50% 100%'),
    'rg':  (f'M{CXB-226} 380 L{CXB-214} 380 L{CXB-212} 525 Q{CXB-220} 540 {CXB-228} 525 Z', '50% 100%'),
    'mor': (f'M{CXB-196} 300 Q{CXB-160} 272 {CXB-118} 266 Q{CXB-100} 272 {CXB-112} 286 Q{CXB-150} 282 {CXB-196} 300 Z', '30% 50%'),
}
for k, (d, o) in pools.items():
    b.append(f'<path class="f6-{k}" style="--o:{o}" d="{d}" fill="{BLOOD}" stroke="#4a0008" stroke-width=".8"/>')
# bleeding source
b.append(f'<g transform="translate({CXB+196} 200)"><path class="f6-src" d="M0 -12 L4 -4 L12 -4 L6 2 L8 11 L0 6 L-8 11 L-6 2 L-12 -4 L-4 -4 Z" fill="#ffe14d" stroke="#b30014" stroke-width="1.5"/></g>')
# flow path
FLOW = f'M{CXB+215} 230 Q{CXB+222} 300 {CXB+220} 420 Q{CXB+218} 520 {CXB+90} 548 Q{CXB} 560 {CXB-90} 548 Q{CXB-218} 520 {CXB-220} 430 Q{CXB-222} 320 {CXB-150} 285'
b.append(f'<path d="{FLOW}" class="f6-flow" stroke="#ffd166" stroke-width="3" fill="none" opacity=".95" marker-end="url(#f6-arr)"/>')

# ---------- labels
L = [  # px, py, tx, ty, title, sub, anchor
    (CXB-170, 170, 168, 150, 'Liver', '', 'end'),
    (CXB-150, 285, 168, 262, 'Morison\u2019s pouch', 'hepatorenal recess', 'end'),
    (CXB-150, 370, 168, 360, 'Right kidney', 'retroperitoneal', 'end'),
    (CXB-220, 470, 168, 470, 'Right paracolic', 'gutter', 'end'),
    (CXB-40, 600, 168, 600, 'Bladder', '', 'end'),
    (CXB-60, 548, 168, 548, 'Rectovesical pouch', 'most dependent space', 'end'),
    (CXB+200, 150, 712, 126, 'Left subphrenic space', 'fills first here', 'start'),
    (CXB+226, 205, 712, 196, 'Spleen (laceration)', 'bleeding source', 'start'),
    (CXB+222, 258, 712, 266, 'Splenorenal recess', '', 'start'),
    (CXB+175, 330, 712, 336, 'Left kidney', '', 'start'),
    (CXB+226, 430, 712, 436, 'Left paracolic gutter', 'flow partly limited', 'start'),
]
for px, py, tx, ty, t, s, an in L:
    b.append(callout(px, py, tx + (0 if an == 'start' else 0), ty, t, s, an))

# ---------- counter
b.append(tbox(140, 704, 580, 56, '#f6f8f9', '#d5dce1', 10))
b.append('<text x="156" y="726" class="k">FREE INTRAPERITONEAL BLOOD (ILLUSTRATIVE)</text>')
for i, (_, _, v, note) in enumerate(phases):
    b.append(f'<g class="f6-ph{i}"><text x="156" y="750" class="t" style="font-size:18px;fill:#a3122a">{v}</text>'
             f'<text x="270" y="749" class="s">{note}</text></g>')

# ---------- ultrasound windows
PX0 = 906
panels = [('LUQ (perisplenic)', U.luq_content, 'sub', 'fluid between diaphragm and spleen'),
          ('Pelvis (sagittal)', U.pelvis_content, 'pel', 'fluid behind and above the bladder'),
          ('RUQ (Morison’s pouch)', U.ruq_content, 'mor', 'black stripe between liver and kidney (fills last here; first after liver injury)')]
defs = ''
for i, (name, fn, cls, note) in enumerate(panels):
    y0 = 84 + i * 228
    b.append(tbox(PX0, y0, 478, 216, '#14181b', '#14181b', 12))
    b.append(f'<text x="{PX0+16}" y="{y0+22}" class="k" style="fill:#cfd8de">{i+1}. {name.upper()}</text>')
    for li, part in enumerate(note.replace(' (', '|(').split('|')):
        b.append(f'<text x="{PX0+16}" y="{y0+40+li*16}" class="s" style="fill:#8fa0aa;font-size:11.5px">{part}</text>')
    cx, ay, r0, r1, a = PX0 + 316, y0 + 14, 14, 196, 42
    pf = f'f6u{i}'
    defs += U.common_defs(pf, cx, ay, r1, seed=5 + i)
    content = fn(cx, ay, r0, r1, pf, fluid_class=f'f6-{cls}')
    clip, body = U.frame(pf, cx, ay, r0, r1, a, content, depth_cm=16)
    defs += clip
    b.append(body)
    # marker of what grows
    b.append(f'<text x="{PX0+16}" y="{y0+200}" class="s" style="fill:#8fa0aa;font-size:11px">synthetic image · head on left</text>')

defs += '''
<filter id="f6-blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>
<radialGradient id="f6-cav" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#f6e1d7"/><stop offset="1" stop-color="#e2b9a6"/></radialGradient>
<radialGradient id="f6-liv" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#b9564a"/><stop offset=".55" stop-color="#8e342b"/><stop offset="1" stop-color="#5e1c16"/></radialGradient>
<radialGradient id="f6-spl" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#a9567a"/><stop offset=".6" stop-color="#7b2f52"/><stop offset="1" stop-color="#4b1730"/></radialGradient>
<radialGradient id="f6-kid" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#c76f72"/><stop offset=".6" stop-color="#9c4249"/><stop offset="1" stop-color="#6a2530"/></radialGradient>
<radialGradient id="f6-blad" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#fff5cf"/><stop offset="1" stop-color="#e6cc7c"/></radialGradient>
<radialGradient id="f6-gb" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#9fc27a"/><stop offset="1" stop-color="#4e7a35"/></radialGradient>
<linearGradient id="f6-bone" x1="0" x2="1"><stop offset="0" stop-color="#efe5cf"/><stop offset=".5" stop-color="#fff9ea"/><stop offset="1" stop-color="#d9c9a6"/></linearGradient>
<linearGradient id="f6-mus" x1="0" x2="1"><stop offset="0" stop-color="#c25b59"/><stop offset=".5" stop-color="#d77b77"/><stop offset="1" stop-color="#a7423f"/></linearGradient>
<linearGradient id="f6-blood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d0202f"/><stop offset=".5" stop-color="#9b0b18"/><stop offset="1" stop-color="#5c0009"/></linearGradient>
<marker id="f6-arr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#ffd166"/></marker>
'''
svg = wrap(W, H, 'Where blood goes: a splenic bleed filling the peritoneal recesses, with matching eFAST windows', css, ''.join(b), defs)
save('fig6_hemoperitoneum_spread', svg, W, H, t_png=T * .8)
