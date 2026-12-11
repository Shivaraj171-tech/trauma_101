"""Animated isometric figure: the circulation as a control loop during hemorrhage.

Writes figures/fig3_circulation_control_loop.svg (animated, CSS + SMIL; plays in browsers and GitHub READMEs)
and, if Playwright is installed, figures/fig3_circulation_control_loop.png (static frame, 3x).
Run from the repository root:  python3 tools/gen_circulation.py
"""
import math, os, asyncio

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, OX, OY = 44, 420, 96
AY, VY = 4.5, 7.2
C30, S30 = math.cos(math.pi / 6), 0.5

def iso(x, y, z=0):
    return (OX + (x - y) * S * C30, OY + (x + y) * S * S30 - z * S)

def pts(*p): return ' '.join(f'{a:.1f},{b:.1f}' for a, b in (iso(*q) for q in p))

def box(x, y, z, w, d, h, top, left, right, extra=''):
    return (f'<g {extra}><polygon points="{pts((x+w,y,z),(x+w,y+d,z),(x+w,y+d,z+h),(x+w,y,z+h))}" fill="{right}"/>'
            f'<polygon points="{pts((x,y+d,z),(x+w,y+d,z),(x+w,y+d,z+h),(x,y+d,z+h))}" fill="{left}"/>'
            f'<polygon points="{pts((x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h))}" fill="{top}"/></g>')

def line(a, b): (x1, y1), (x2, y2) = iso(*a), iso(*b); return f'M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}'

def pipe(path, base, mid, hi, cells, cls):
    return (f'<path d="{path}" stroke="{base}" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{path}" stroke="{mid}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{path}" stroke="{cells}" stroke-width="7" fill="none" stroke-linecap="round" class="{cls}"/>'
            f'<path d="{path}" stroke="{hi}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7" transform="translate(0 -5)"/>')

def cylinder(cx, cy, z, r, h, body, top, liquid=None, level=.6):
    X, Y = iso(cx, cy, z); _, Yt = iso(cx, cy, z + h)
    rx, ry = r * S * 1.2247, r * S * 0.7071
    out = f'<path d="M{X-rx:.1f} {Y:.1f} L{X-rx:.1f} {Yt:.1f} A{rx:.1f} {ry:.1f} 0 0 1 {X+rx:.1f} {Yt:.1f} L{X+rx:.1f} {Y:.1f} A{rx:.1f} {ry:.1f} 0 0 1 {X-rx:.1f} {Y:.1f} Z" fill="{body}"/>'
    if liquid:
        _, Yl = iso(cx, cy, z + h * level)
        out += (f'<path d="M{X-rx+3:.1f} {Y-2:.1f} L{X-rx+3:.1f} {Yl:.1f} A{rx-3:.1f} {ry-2:.1f} 0 0 0 {X+rx-3:.1f} {Yl:.1f} L{X+rx-3:.1f} {Y-2:.1f} A{rx-3:.1f} {ry-2:.1f} 0 0 1 {X-rx+3:.1f} {Y-2:.1f} Z" fill="{liquid}" opacity=".9"/>'
                f'<ellipse cx="{X:.1f}" cy="{Yl:.1f}" rx="{rx-3:.1f}" ry="{ry-2:.1f}" fill="#7d93dd" opacity=".95" class="cl-wave"/>')
    out += f'<ellipse cx="{X:.1f}" cy="{Yt:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top}" opacity=".55" stroke="#ffffff" stroke-opacity=".7"/>'
    return out

def callout(px, py, tx, ty, title, sub, anchor='start'):
    return (f'<path d="M{px:.1f} {py:.1f} L{tx:.1f} {ty:.1f}" stroke="#56606a" stroke-width="1" fill="none"/>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="#56606a"/>'
            f'<text x="{tx + (6 if anchor=="start" else -6):.1f}" y="{ty-2:.1f}" text-anchor="{anchor}" class="cl-t">{title}</text>'
            f'<text x="{tx + (6 if anchor=="start" else -6):.1f}" y="{ty+15:.1f}" text-anchor="{anchor}" class="cl-s">{sub}</text>')

W, H = 1040, 700
parts = []
# ---- platform + grid
parts.append(box(-0.6, -0.6, -0.35, 13.4, 9.8, 0.35, '#f1f4f6', '#dfe5e9', '#cfd7dc'))
grid = ''.join(f'<path d="{line((i,-0.6,0),(i,9.2,0))}"/>' for i in range(0, 13)) + ''.join(f'<path d="{line((-0.6,j,0),(12.8,j,0))}"/>' for j in range(0, 10))
parts.append(f'<g stroke="#e2e8ec" stroke-width="1">{grid}</g>')

# ---- controller console (brainstem), back-right corner
CXa, CYa = 4.2, -0.2
parts.append(box(CXa, CYa, 0, 2.6, 1.5, 1.5, '#4b5964', '#3a4650', '#2c363e'))
fx = CXa + 2.6
parts.append(f'<polygon points="{pts((fx,CYa+0.2,0.3),(fx,CYa+1.3,0.3),(fx,CYa+1.3,1.25),(fx,CYa+0.2,1.25))}" fill="#0b141a"/>')
ecgp = []
for i in range(23):
    t = i / 22; yy = CYa + 0.28 + t * 0.95
    ph = (i % 11)
    zz = 0.72 + {3: 0.0, 4: 0.32, 5: -0.3, 6: 0.12}.get(ph, 0.0)
    ecgp.append(iso(fx, yy, zz))
ecg = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in ecgp)
parts.append(f'<path d="{ecg}" stroke="#5cf0a0" stroke-width="2" fill="none" stroke-linejoin="round" class="cl-ecg"/>')
bx, by = iso(CXa + 1.3, CYa + 0.75, 2.55)
parts.append(f'<g class="cl-glow"><ellipse cx="{bx:.1f}" cy="{by+30:.1f}" rx="46" ry="12" fill="#5cc6cf" opacity=".25"/></g>'
             f'<g transform="translate({bx-38:.1f} {by-26:.1f})"><path d="M10 34 Q8 6 38 4 Q70 6 68 32 Q74 50 56 54 Q40 60 22 54 Q4 50 10 34 Z" fill="url(#cl-brain)" stroke="#b5677a"/>'
             '<path d="M22 22 Q32 14 40 24 Q48 34 58 22 M18 40 Q30 32 40 40 Q50 48 62 38 M38 6 L38 54" stroke="#b5677a" stroke-width="1.4" fill="none"/>'
             '<path d="M34 54 Q36 66 42 74" stroke="#d99aa6" stroke-width="8" stroke-linecap="round" fill="none"/></g>')

# ---- arterial pipe (heart -> organs) with gauge and valve
art = line((2.5, AY, 1.25), (10.3, AY, 1.25))
parts.append(pipe(art, '#7d1620', '#c42e3a', '#ff8a92', '#e9606b', 'cl-flowA'))
# gauge
gx, gy = iso(4.0, AY, 1.25); gtx, gty = iso(4.0, AY, 2.55)
parts.append(f'<path d="M{gx:.1f} {gy:.1f} L{gtx:.1f} {gty+16:.1f}" stroke="#56606a" stroke-width="5"/>'
             f'<circle cx="{gtx:.1f}" cy="{gty:.1f}" r="20" fill="#ffffff" stroke="#56606a" stroke-width="4"/>'
             f'<path d="M{gtx-13:.1f} {gty+6:.1f} A14 14 0 0 1 {gtx+13:.1f} {gty+6:.1f}" stroke="#e3e8eb" stroke-width="4" fill="none"/>'
             f'<g class="cl-needle" style="transform-origin:{gtx:.1f}px {gty:.1f}px"><path d="M{gtx:.1f} {gty:.1f} L{gtx+11:.1f} {gty-10:.1f}" stroke="#a3122a" stroke-width="3" stroke-linecap="round"/></g>'
             f'<circle cx="{gtx:.1f}" cy="{gty:.1f}" r="3" fill="#151a1e"/>')
# valve (arterioles)
vx, vy = iso(8.4, AY, 1.25)
parts.append(f'<g class="cl-valve" style="transform-origin:{vx:.1f}px {vy:.1f}px">'
             + box(8.15, AY-0.3, 0.95, 0.5, 0.6, 0.6, '#f6d36b', '#e2b74a', '#c99a2e') +
             f'</g><g transform="translate({vx:.1f} {vy-12:.1f})"><path d="M0 0 L0 -10" stroke="#9a5b00" stroke-width="3"/><ellipse cx="0" cy="-12" rx="13" ry="7" fill="none" stroke="#9a5b00" stroke-width="3"/></g>')

# ---- organs block
parts.append(box(10.3, 3.4, 0, 2.0, 5.0, 1.7, '#fbe9df', '#efd2c3', '#e1bca9'))
icons = [(10.9, 3.9, 'brain'), (10.9, 5.0, 'heart'), (10.9, 6.1, 'gut'), (10.9, 7.2, 'kidney')]
for x, y, k in icons:
    X, Y = iso(x + .4, y + .2, 1.7)
    if k == 'brain': parts.append(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="15" ry="10" fill="url(#cl-brain)" stroke="#b5677a"/>')
    if k == 'heart': parts.append(f'<path d="M{X:.1f} {Y+9:.1f} l-12 -10 q-6 -10 4 -12 q6 0 8 6 q2 -6 8 -6 q10 2 4 12 z" fill="#c22a3d"/>')
    if k == 'gut': parts.append(f'<rect x="{X-14:.1f}" y="{Y-6:.1f}" width="28" height="12" rx="6" fill="#e3a688"/>')
    if k == 'kidney': parts.append(f'<path d="M{X-6:.1f} {Y-10:.1f} q-12 8 -2 18 q10 6 12 -4 q-6 -2 0 -8 q-2 -8 -10 -6 z" fill="#9c4436"/>')

# ---- venous pipe (organs -> heart) with reservoir and leak
ven = line((10.3, VY, 0.7), (2.0, VY, 0.7))
parts.append(pipe(ven, '#1f2d66', '#3a4c9c', '#8b9ce0', '#6f83d0', 'cl-flowV'))
parts.append(cylinder(6.8, VY, 0.25, 0.85, 1.6, 'url(#cl-glass)', '#e8f0ff', liquid='#3a4c9c', level=.55))
lx, ly = iso(4.6, VY, 0.55)
parts.append(f'<ellipse cx="{lx+4:.1f}" cy="{ly+58:.1f}" rx="34" ry="9" fill="#a3122a" opacity=".55" class="cl-pool"/>'
             + ''.join(f'<path d="M{lx:.1f} {ly:.1f} q-4 8 0 12 q4 -4 0 -12 z" fill="#a3122a" class="cl-drop" style="animation-delay:{d}s"/>' for d in (0, .55, 1.1)))

# ---- heart (pump) on plinth
parts.append(box(1.0, 5.0, 0, 1.9, 1.9, 0.45, '#e9edf0', '#d5dce1', '#c2cbd1'))
hx, hy = iso(2.0, 5.9, 1.55)
parts.append(f'<g class="cl-heart" style="transform-origin:{hx:.1f}px {hy:.1f}px">'
             f'<ellipse cx="{hx+4:.1f}" cy="{hy+56:.1f}" rx="48" ry="12" fill="#000" opacity=".12"/>'
             f'<g transform="translate({hx-52:.1f} {hy-62:.1f})">'
             '<path d="M44 26 Q42 4 60 2 Q78 2 80 20" stroke="#c42e3a" stroke-width="14" fill="none" stroke-linecap="round"/>'
             '<path d="M30 30 Q28 12 34 4" stroke="#4d62ad" stroke-width="12" fill="none" stroke-linecap="round"/>'
             '<path d="M30 30 Q20 22 30 18 Q46 10 70 22 Q100 36 98 70 Q94 102 62 116 Q40 122 26 104 Q6 80 14 52 Q18 38 30 30 Z" fill="url(#cl-heartG)" stroke="#6e1414" stroke-width="1.5"/>'
             '<path d="M44 30 Q66 62 58 114" stroke="#f3d394" stroke-width="4" fill="none" opacity=".85"/>'
             '<path d="M44 30 Q66 62 58 114" stroke="#9c1f1f" stroke-width="1.2" fill="none"/>'
             '<ellipse cx="46" cy="44" rx="14" ry="8" fill="#fff" opacity=".22"/></g></g>')

# ---- nerve signal paths (animated)
def curve(a, b, lift=60):
    (x1, y1), (x2, y2) = a, b
    return f'M{x1:.1f} {y1:.1f} Q{(x1+x2)/2:.1f} {min(y1,y2)-lift:.1f} {x2:.1f} {y2:.1f}'
cTop = (bx, by - 30)
sigs = {'in': curve((gtx + 6, gty - 22), (bx - 34, by - 4), 40),
        'heart': curve((bx - 30, by - 24), (hx + 22, hy - 74), 125),
        'valve': curve((bx + 30, by + 6), (vx + 4, vy - 50), 30),
        'vein': curve((bx + 10, by + 26), iso(6.8, VY, 1.95), -30)}
for k, d in sigs.items():
    parts.append(f'<path id="cl-s-{k}" d="{d}" stroke="#0d5c63" stroke-width="2.2" fill="none" stroke-dasharray="6 6" class="cl-sig"/>')
    rev = k == 'in'
    parts.append(f'<circle r="5" fill="#2bd1dc" stroke="#fff" stroke-width="1.5"><animateMotion dur="1.8s" repeatCount="indefinite" begin="{0 if rev else -0.9}s"><mpath href="#cl-s-{k}" xlink:href="#cl-s-{k}"/></animateMotion></circle>')

# ---- callouts
def P(x, y, z): return iso(x, y, z)
c = []
c.append(callout(hx - 48, hy - 4, 186, hy - 4, 'Heart: the pump', 'CO = HR × SV', 'end'))
c.append(callout(gtx - 14, gty - 14, gtx - 54, gty - 70, 'Pressure sensor', 'baroreceptors', 'end'))
c.append(callout(bx + 36, by - 10, bx + 86, by - 40, 'Brainstem: the controller', 'raises HR; squeezes arterioles and veins', 'start'))
c.append(callout(vx + 18, vy - 6, vx + 96, vy - 26, 'Arterioles: valves', 'systemic vascular resistance (SVR)', 'start'))
ox_, oy_ = iso(12.3, 6.0, 1.0)
c.append(callout(ox_, oy_, ox_ + 36, oy_, 'Organs', 'brain and heart protected;', 'start'))
c.append(f'<text x="{ox_+42:.1f}" y="{oy_+30:.1f}" class="cl-s">gut, kidney and skin starved</text>')
tx_, ty_ = iso(6.8, VY + 0.75, 0.4)
c.append(callout(tx_, ty_, tx_ - 40, ty_ + 70, 'Veins: the reservoir', 'most of the blood volume', 'start'))
c.append(callout(lx - 26, ly + 60, lx - 70, ly + 100, 'Bleeding: the leak', 'the disturbance the loop must absorb', 'end'))
parts.append('<g>' + ''.join(c) + '</g>')
# legend
lg = ('<g transform="translate(36 610)" class="cl-s">'
      '<rect x="0" y="-4" width="26" height="8" rx="4" fill="#c42e3a"/><text x="34" y="4">arterial flow</text>'
      '<rect x="0" y="16" width="26" height="8" rx="4" fill="#3a4c9c"/><text x="34" y="24">venous return</text>'
      '<path d="M0 40 H26" stroke="#0d5c63" stroke-width="2.2" stroke-dasharray="6 6"/><circle cx="13" cy="40" r="4" fill="#2bd1dc"/><text x="34" y="44">nerve signals</text></g>')
parts.append(lg)

style = '''<style>
.cl-t{font:700 15px Helvetica,Arial,sans-serif;fill:#151a1e}
.cl-s{font:12.5px Helvetica,Arial,sans-serif;fill:#56606a}
.cl-flowA{stroke-dasharray:3 13;animation:cl-flow 1s linear infinite}
.cl-flowV{stroke-dasharray:3 13;animation:cl-flow 1.6s linear infinite}
.cl-sig{animation:cl-flow 1.2s linear infinite}
@keyframes cl-flow{to{stroke-dashoffset:-32}}
.cl-heart{animation:cl-beat .9s ease-in-out infinite}
@keyframes cl-beat{0%,100%{transform:scale(1)}12%{transform:scale(1.07)}24%{transform:scale(.97)}36%{transform:scale(1.03)}}
.cl-needle{animation:cl-needle 2.4s ease-in-out infinite}
@keyframes cl-needle{0%,100%{transform:rotate(0)}50%{transform:rotate(-38deg)}}
.cl-valve{animation:cl-valve 2.4s ease-in-out infinite}
@keyframes cl-valve{0%,100%{transform:scale(1)}50%{transform:scale(1.12,.86)}}
.cl-drop{animation:cl-drop 1.65s ease-in infinite}
@keyframes cl-drop{0%{transform:translateY(0);opacity:0}10%{opacity:1}85%{opacity:1}100%{transform:translateY(52px);opacity:0}}
.cl-pool{animation:cl-pool 3.3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes cl-pool{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
.cl-glow{animation:cl-glow 1.8s ease-in-out infinite}
@keyframes cl-glow{0%,100%{opacity:.4}50%{opacity:1}}
.cl-ecg{stroke-dasharray:180;animation:cl-ecg 1.8s linear infinite}
@keyframes cl-ecg{from{stroke-dashoffset:180}to{stroke-dashoffset:0}}
.cl-wave{animation:cl-wave 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes cl-wave{0%,100%{transform:translateY(0)}50%{transform:translateY(2px)}}
@media (prefers-reduced-motion:reduce){.cl-flowA,.cl-flowV,.cl-sig,.cl-heart,.cl-needle,.cl-valve,.cl-drop,.cl-pool,.cl-glow,.cl-ecg,.cl-wave{animation:none}}
</style>'''
defs = '''<defs>
<radialGradient id="cl-brain" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffdbe1"/><stop offset="1" stop-color="#e69aa6"/></radialGradient>
<radialGradient id="cl-heartG" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#f06a5e"/><stop offset=".6" stop-color="#c23432"/><stop offset="1" stop-color="#7a1616"/></radialGradient>
<linearGradient id="cl-glass" x1="0" x2="1"><stop offset="0" stop-color="#c9d6f2" stop-opacity=".55"/><stop offset=".35" stop-color="#ffffff" stop-opacity=".75"/><stop offset="1" stop-color="#aebee6" stop-opacity=".55"/></linearGradient>
</defs>'''
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
       f'<title>The circulation as a control loop during hemorrhage</title>{style}{defs}'
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + '\n'.join(parts) +
       f'<text x="{W-16}" y="{H-12}" text-anchor="end" class="cl-s" style="font-size:10.5px">Original illustration, trauma_101 project. Schematic.</text></svg>\n')
path = os.path.join(ROOT, 'figures', 'fig3_circulation_control_loop.svg')
open(path, 'w').write(svg)
print('wrote', path)

async def png():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(device_scale_factor=3, viewport={'width': W, 'height': H})
        await pg.set_content('<html><body style="margin:0">' + svg + '</body></html>')
        await pg.wait_for_timeout(1300)
        await pg.locator('body > svg').screenshot(path=path.replace('.svg', '.png'))
        await b.close()
try:
    asyncio.run(png()); print('wrote PNG')
except ImportError:
    print('Playwright not installed: skipped PNG')
