"""Shared helpers for the animated figures (isometric projection, shapes, text, saving).

All figures are self-contained SVG with CSS keyframe and SMIL animation, so they play in
browsers, in GitHub READMEs (via <img>) and in the course page. A static PNG (3x) is written
alongside each SVG for papers and slides.
"""
import math, os, asyncio

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, 'figures')
C30 = math.cos(math.pi / 6)
FONT = "Helvetica,Arial,sans-serif"

BASE_CSS = f'''
.t{{font:700 15px {FONT};fill:#151a1e}}
.s{{font:12.5px {FONT};fill:#56606a}}
.h{{font:700 19px {FONT};fill:#151a1e}}
.k{{font:700 11px {FONT};fill:#56606a;letter-spacing:.08em}}
.w{{font:700 13px {FONT};fill:#ffffff}}
.m{{font:12px ui-monospace,Menlo,Consolas,monospace;fill:#151a1e}}
'''


class Iso:
    """Isometric projection with scale S (px per unit) and origin (OX, OY)."""
    def __init__(self, S, OX, OY):
        self.S, self.OX, self.OY = S, OX, OY

    def p(self, x, y, z=0):
        return (self.OX + (x - y) * self.S * C30, self.OY + (x + y) * self.S * 0.5 - z * self.S)

    def pts(self, *P):
        return ' '.join(f'{a:.1f},{b:.1f}' for a, b in (self.p(*q) for q in P))

    def poly(self, P, fill, extra=''):
        return f'<polygon points="{self.pts(*P)}" fill="{fill}" {extra}/>'

    def box(self, x, y, z, w, d, h, top, left, right, extra='', stroke=None):
        st = f' stroke="{stroke}" stroke-width="1" stroke-linejoin="round"' if stroke else ''
        return (f'<g {extra}>'
                f'<polygon points="{self.pts((x+w,y,z),(x+w,y+d,z),(x+w,y+d,z+h),(x+w,y,z+h))}" fill="{right}"{st}/>'
                f'<polygon points="{self.pts((x,y+d,z),(x+w,y+d,z),(x+w,y+d,z+h),(x,y+d,z+h))}" fill="{left}"{st}/>'
                f'<polygon points="{self.pts((x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h))}" fill="{top}"{st}/></g>')

    def path(self, P, close=False):
        s = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in (self.p(*q) for q in P))
        return s + (' Z' if close else '')

    def ellipse_top(self, cx, cy, z, r):
        X, Y = self.p(cx, cy, z)
        return X, Y, r * self.S * 1.2247, r * self.S * 0.7071


def shade(hex_color, f):
    """Lighten (f>0) or darken (f<0) a #rrggbb colour."""
    h = hex_color.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    if f >= 0: r, g, b = (int(c + (255 - c) * f) for c in (r, g, b))
    else: r, g, b = (int(c * (1 + f)) for c in (r, g, b))
    return f'#{r:02x}{g:02x}{b:02x}'


def tbox(x, y, w, h, fill='#ffffff', stroke='#d5dce1', r=8, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'


def callout(px, py, tx, ty, title, sub='', anchor='start', color='#56606a'):
    dx = 6 if anchor == 'start' else -6
    out = (f'<path d="M{px:.1f} {py:.1f} L{tx:.1f} {ty:.1f}" stroke="{color}" stroke-width="1" fill="none"/>'
           f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{color}"/>'
           f'<text x="{tx+dx:.1f}" y="{ty-2:.1f}" text-anchor="{anchor}" class="t">{title}</text>')
    if sub:
        out += f'<text x="{tx+dx:.1f}" y="{ty+15:.1f}" text-anchor="{anchor}" class="s">{sub}</text>'
    return out


def wrap(W, H, title, css, body, defs='', credit=True, bg='#ffffff'):
    cr = (f'<text x="{W-14}" y="{H-10}" text-anchor="end" class="s" style="font-size:10.5px">'
          f'Original illustration, trauma_101 project. Schematic, not to scale.</text>') if credit else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">'
            f'<title>{title}</title><style>{BASE_CSS}{css}</style><defs>{defs}</defs>'
            f'<rect width="{W}" height="{H}" fill="{bg}"/>{body}{cr}</svg>\n')


def save(name, svg, W, H, t_png=None):
    """Write figures/<name>.svg and a PNG frame at t_png seconds (default: let it run 1.5 s)."""
    import xml.dom.minidom
    xml.dom.minidom.parseString(svg)  # fail loudly on invalid XML (an <img> would not render it)
    path = os.path.join(FIG, name + '.svg')
    open(path, 'w').write(svg)

    async def png():
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            b = await p.chromium.launch()
            pg = await b.new_page(device_scale_factor=3, viewport={'width': W, 'height': H})
            await pg.set_content('<html><body style="margin:0">' + svg + '</body></html>')
            if t_png is None:
                await pg.wait_for_timeout(1500)
            else:
                await seek(pg, t_png)
            await pg.locator('body > svg').screenshot(path=path.replace('.svg', '.png'))
            await b.close()
    try:
        asyncio.run(png())
    except ImportError:
        print('Playwright not installed: PNG skipped')
    print('wrote', os.path.relpath(path, ROOT))
    return path


async def seek(pg, t):
    """Freeze all CSS and SMIL animations at time t (seconds)."""
    await pg.evaluate('''(t)=>{
      for (const a of document.getAnimations()) { a.pause(); a.currentTime = t*1000; }
      for (const s of document.querySelectorAll('svg')) { if (s.pauseAnimations) { s.pauseAnimations(); s.setCurrentTime(t); } }
    }''', t)
    await pg.wait_for_timeout(120)
