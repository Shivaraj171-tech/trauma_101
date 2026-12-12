"""Realistic-looking synthetic ultrasound views (SVG), for the animated figures.

Each function returns (defs, body) strings. Views are drawn as curvilinear sectors with speckle texture,
depth attenuation, near-field clutter, bright specular interfaces and anechoic fluid. They are
illustrations built from shapes and noise, not real patient images.

Conventions follow emergency ultrasound: in longitudinal/coronal views the patient's head is on the
left of the screen.
"""
import math


def sector_path(cx, ay, r0, r1, a_deg, a0=None, a1=None):
    a0 = -a_deg if a0 is None else a0
    a1 = a_deg if a1 is None else a1
    def P(r, a):
        t = math.radians(a)
        return cx + r * math.sin(t), ay + r * math.cos(t)
    p0, p1, p2, p3 = P(r0, a0), P(r1, a0), P(r1, a1), P(r0, a1)
    return (f'M{p0[0]:.1f} {p0[1]:.1f} L{p1[0]:.1f} {p1[1]:.1f} A{r1} {r1} 0 0 0 {p2[0]:.1f} {p2[1]:.1f} '
            f'L{p3[0]:.1f} {p3[1]:.1f} A{r0} {r0} 0 0 1 {p0[0]:.1f} {p0[1]:.1f} Z')


def common_defs(pfx, cx, ay, r1, seed=3):
    """Speckle filter, attenuation gradient."""
    return (f'<filter id="{pfx}-spk" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">'
            f'<feGaussianBlur in="SourceGraphic" stdDeviation="2.2" result="sg"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.11 0.6" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.0 0 0 0 -0.45" result="g"/>'
            f'<feComposite in="sg" in2="g" operator="arithmetic" k1="0.95" k2="0.3" k3="0" k4="0" result="m"/>'
            f'<feGaussianBlur in="m" stdDeviation=".45" result="b"/>'
            f'<feComposite in="b" in2="SourceAlpha" operator="in"/></filter>'
            f'<filter id="{pfx}-soft"><feGaussianBlur stdDeviation="1.6"/></filter>'
            f'<filter id="{pfx}-soft3"><feGaussianBlur stdDeviation="3"/></filter>'
            f'<radialGradient id="{pfx}-att" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{ay}" r="{r1}">'
            f'<stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".55" stop-color="#000" stop-opacity=".05"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".62"/></radialGradient>')


def frame(pfx, cx, ay, r0, r1, a, content, reveal=None, label='', depth_cm=16):
    """Wrap content in a sector with speckle, attenuation, near field and depth marks."""
    sp = sector_path(cx, ay, r0, r1, a)
    clip = f'<clipPath id="{pfx}-clip"><path d="{sp}"/></clipPath>'
    body = (f'<path d="{sp}" fill="#060606"/>'
            f'<g clip-path="url(#{pfx}-clip)">'
            + (f'<g clip-path="url(#{pfx}-rev)">' if reveal else '<g>') +
            f'<g filter="url(#{pfx}-spk)">{content}</g>'
            f'<path d="{sp}" fill="url(#{pfx}-att)"/>'
            '</g></g>'
            f'<path d="{sp}" fill="none" stroke="#2a2f33" stroke-width="1"/>')
    # depth marks
    for k in range(0, depth_cm + 1, 2):
        r = r0 + (r1 - r0) * k / depth_cm
        t = math.radians(a + 2)
        x, y = cx + r * math.sin(t), ay + r * math.cos(t)
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="#8fa0aa"/>'
        if k % 4 == 0:
            body += f'<text x="{x+6:.1f}" y="{y+4:.1f}" style="font:10px Helvetica,Arial,sans-serif;fill:#8fa0aa">{k}</text>'
    if label:
        body += f'<text x="{cx - r1*math.sin(math.radians(a)) + 4:.1f}" y="{ay + 16:.1f}" style="font:700 11px Helvetica,Arial,sans-serif;fill:#cfd8de">{label}</text>'
    # orientation marker (head on screen left)
    body += f'<circle cx="{cx - r0*math.sin(math.radians(a)) - 14:.1f}" cy="{ay + r0*math.cos(math.radians(a)) - 2:.1f}" r="4" fill="#3fb6d8"/>'
    return clip, body


def reveal_defs(pfx, cx, ay, r1, a, dur, steps=24, begin='0s'):
    """clipPath whose wedge grows from -a to +a over dur seconds (line-by-line build)."""
    vals = []
    R = r1 * 1.2
    for i in range(steps + 1):
        ang = -a + 2 * a * i / steps
        pts = [(cx, ay)]
        for j in range(steps + 1):
            aa = -a - 2 + (ang + a + 2) * j / steps
            t = math.radians(aa)
            pts.append((cx + R * math.sin(t), ay + R * math.cos(t)))
        vals.append(' '.join(f'{x:.1f},{y:.1f}' for x, y in pts))
    return (f'<clipPath id="{pfx}-rev"><polygon points="{vals[0]}">'
            f'<animate attributeName="points" values="{";".join(vals)}" dur="{dur}s" begin="{begin}" repeatCount="indefinite"/></polygon></clipPath>')


def near_field(cx, ay, r0, a):
    """Skin, fat, muscle bands and reverberation just under the probe."""
    out = ''
    for r, w, g, op in [(r0 + 3, 3, '#d9d9d9', .95), (r0 + 12, 9, '#3a3a3a', 1), (r0 + 22, 2, '#bdbdbd', .8),
                        (r0 + 30, 10, '#6c6c6c', 1), (r0 + 41, 2.5, '#c9c9c9', .85)]:
        out += (f'<path d="{sector_path(cx, ay, r - w/2, r + w/2, a + 3)}" fill="{g}" opacity="{op}"/>')
    return out


def ruq_content(cx, ay, r0, r1, pfx, fluid_class='', fluid_anim='', fluid=True):
    """Coronal RUQ (Morison's pouch) view, head on screen left.
    Liver fills the near field; the diaphragm curves down on the left with mirror-image liver beyond it;
    the right kidney lies deep and right of centre; the hepatorenal recess runs between them; a rib
    shadow crosses the right edge. Designed for a sector of about +/-45 degrees."""
    s = (r1 - r0) / 300.0
    def X(u): return cx + u * s
    def Y(v): return ay + r0 + v * s
    c = f'<path d="{sector_path(cx, ay, r0, r1, 60)}" fill="#525252"/>'
    # liver parenchyma, capsule curving under the abdominal wall
    c += (f'<path d="M{X(-300)} {Y(52)} Q{X(0)} {Y(36)} {X(300)} {Y(60)} L{X(300)} {Y(150)} '
          f'Q{X(215)} {Y(150)} {X(160)} {Y(178)} Q{X(70)} {Y(170)} {X(0)} {Y(196)} Q{X(-70)} {Y(225)} {X(-100)} {Y(300)} L{X(-300)} {Y(300)} Z" fill="#8a8a8a"/>')
    c += f'<path d="M{X(-300)} {Y(52)} Q{X(0)} {Y(36)} {X(300)} {Y(60)}" stroke="#d6d6d6" stroke-width="{2.4*s:.1f}" fill="none"/>'
    # hepatic and portal vessels: anechoic, portal ones with bright walls
    for (u, v, rx, ry, rot, wall) in [(-35, 105, 15, 8, -25, 1), (55, 95, 10, 5, 12, 1), (-75, 150, 8, 6, -40, 0), (115, 125, 7, 4, 8, 1), (10, 140, 6, 4, 0, 0)]:
        if wall:
            c += f'<ellipse cx="{X(u)}" cy="{Y(v)}" rx="{rx*s*1.35:.1f}" ry="{ry*s*1.5:.1f}" transform="rotate({rot} {X(u)} {Y(v)})" fill="#cfcfcf"/>'
        c += f'<ellipse cx="{X(u)}" cy="{Y(v)}" rx="{rx*s:.1f}" ry="{ry*s:.1f}" transform="rotate({rot} {X(u)} {Y(v)})" fill="#151515"/>'
    # diaphragm and mirror image
    c += (f'<path d="M{X(-60)} {Y(60)} Q{X(-165)} {Y(150)} {X(-150)} {Y(300)} L{X(-300)} {Y(300)} L{X(-300)} {Y(60)} Z" fill="#7d7d7d"/>'
          f'<path d="M{X(-60)} {Y(60)} Q{X(-165)} {Y(150)} {X(-150)} {Y(300)}" stroke="#f3f3f3" stroke-width="{6*s:.1f}" fill="none"/>')
    # kidney with perirenal fat
    kx, ky, krx, kry = X(70), Y(250), 92 * s, 40 * s
    c += f'<ellipse cx="{kx}" cy="{ky}" rx="{krx*1.2:.1f}" ry="{kry*1.45:.1f}" transform="rotate(-10 {kx} {ky})" fill="#b6b6b6"/>'
    c += f'<ellipse cx="{kx}" cy="{ky}" rx="{krx:.1f}" ry="{kry:.1f}" transform="rotate(-10 {kx} {ky})" fill="#626262"/>'
    for k in range(6):
        ang = math.radians(-170 + k * 32)
        px, py = kx + krx * .66 * math.cos(ang), ky + kry * .62 * math.sin(ang)
        c += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{10*s:.1f}" ry="{6*s:.1f}" transform="rotate({math.degrees(ang)+90:.0f} {px:.1f} {py:.1f})" fill="#3e3e3e"/>'
    c += (f'<path d="M{kx-krx*.62:.1f} {ky+2:.1f} Q{kx-krx*.25:.1f} {ky-kry*.5:.1f} {kx+krx*.05:.1f} {ky-kry*.12:.1f} Q{kx+krx*.4:.1f} {ky-kry*.42:.1f} {kx+krx*.6:.1f} {ky:.1f} '
          f'Q{kx+krx*.25:.1f} {ky+kry*.45:.1f} {kx-krx*.1:.1f} {ky+kry*.22:.1f} Q{kx-krx*.4:.1f} {ky+kry*.4:.1f} {kx-krx*.62:.1f} {ky+2:.1f} Z" fill="#d4d4d4"/>')
    # hepatorenal interface (bright) and fluid stripe
    c += f'<path d="M{X(-70)} {Y(228)} Q{X(0)} {Y(206)} {X(70)} {Y(203)} Q{X(140)} {Y(198)} {X(200)} {Y(214)}" stroke="#e9e9e9" stroke-width="{3.2*s:.1f}" fill="none"/>'
    if fluid:
        c += (f'<path class="{fluid_class}" d="M{X(-70)} {Y(226)} Q{X(0)} {Y(190)} {X(70)} {Y(184)} Q{X(150)} {Y(176)} {X(215)} {Y(205)} '
              f'Q{X(140)} {Y(196)} {X(70)} {Y(201)} Q{X(0)} {Y(204)} {X(-70)} {Y(226)} Z" fill="#000">{fluid_anim}</path>')
    # posterior muscles and deep field
    c += f'<path d="M{X(-190)} {Y(318)} Q{X(60)} {Y(300)} {X(300)} {Y(318)} L{X(300)} {Y(420)} L{X(-190)} {Y(420)} Z" fill="#4c4c4c"/>'
    # rib shadow on the right edge
    c += f'<path d="{sector_path(cx, ay, r0 + 18, r1 + 20, 0, 31, 50)}" fill="#030303" opacity=".9" filter="url(#{pfx}-soft3)"/>'
    c += near_field(cx, ay, r0, 60)
    return c


def lung_content(cx, ay, r0, r1, pfx, sliding=True, a=28):
    """Longitudinal anterior chest ("bat sign"): two rib tops with full shadows, the bright pleural line
    between them slightly deeper, and A-lines (reverberations) at multiples of the pleural depth."""
    s = (r1 - r0) / 300.0
    def Y(v): return ay + r0 + v * s
    c = f'<path d="{sector_path(cx, ay, r0, r1, a + 4)}" fill="#3a3a3a"/>'
    c += near_field(cx, ay, r0, a + 4)
    pl = Y(70)
    rr = pl - ay  # radius of pleural line
    ri = a * 0.42
    for a0, a1 in [(-a - 4, -ri), (ri, a + 4)]:
        c += f'<path d="{sector_path(cx, ay, rr - 14*s, r1 + 10, 0, a0, a1)}" fill="#020202"/>'
        c += f'<path d="{sector_path(cx, ay, rr - 20*s, rr - 13*s, 0, a0 + 1.5, a1 - 1.5)}" fill="#f2f2f2"/>'
    c += f'<path d="{sector_path(cx, ay, rr - 1, rr + 8*s, 0, -ri - 1, ri + 1)}" fill="#ffffff"/>'
    for m, op in [(2, .6), (3, .38), (4, .2)]:
        rm = r0 + (rr - r0) * m
        if rm < r1:
            c += f'<path d="{sector_path(cx, ay, rm, rm + 4*s, 0, -ri, ri)}" fill="#d8d8d8" opacity="{op}"/>'
    return c, pl


def luq_content(cx, ay, r0, r1, pfx, fluid_class='', fluid=True):
    """Coronal LUQ view, head on screen left: diaphragm arching over the spleen; fluid collects
    first between diaphragm and spleen (subphrenic), then splenorenal; left kidney deep right."""
    s = (r1 - r0) / 300.0
    def X(u): return cx + u * s
    def Y(v): return ay + r0 + v * s
    c = f'<path d="{sector_path(cx, ay, r0, r1, 60)}" fill="#4e4e4e"/>'
    # lung above diaphragm (left of screen) - grey with mirror
    c += f'<path d="M{X(-300)} {Y(40)} L{X(-20)} {Y(40)} Q{X(-120)} {Y(140)} {X(-120)} {Y(320)} L{X(-300)} {Y(320)} Z" fill="#6f6f6f"/>'
    # spleen
    c += (f'<path d="M{X(-70)} {Y(120)} Q{X(20)} {Y(70)} {X(140)} {Y(95)} Q{X(220)} {Y(120)} {X(230)} {Y(170)} '
          f'Q{X(120)} {Y(205)} {X(20)} {Y(215)} Q{X(-60)} {Y(200)} {X(-70)} {Y(120)} Z" fill="#9a9a9a"/>')
    c += f'<path d="M{X(-70)} {Y(120)} Q{X(20)} {Y(70)} {X(140)} {Y(95)} Q{X(220)} {Y(120)} {X(230)} {Y(170)}" stroke="#dcdcdc" stroke-width="{2*s:.1f}" fill="none"/>'
    # diaphragm arching over spleen
    c += f'<path d="M{X(-20)} {Y(40)} Q{X(-120)} {Y(140)} {X(-120)} {Y(320)}" stroke="#f2f2f2" stroke-width="{6*s:.1f}" fill="none"/>'
    c += f'<path d="M{X(-20)} {Y(40)} Q{X(60)} {Y(50)} {X(160)} {Y(70)}" stroke="#ececec" stroke-width="{5*s:.1f}" fill="none"/>'
    if fluid:
        c += (f'<path class="{fluid_class}" d="M{X(-95)} {Y(150)} Q{X(-70)} {Y(70)} {X(40)} {Y(58)} Q{X(120)} {Y(60)} {X(175)} {Y(80)} '
              f'Q{X(110)} {Y(80)} {X(20)} {Y(82)} Q{X(-55)} {Y(100)} {X(-95)} {Y(150)} Z" fill="#000"/>')
    # kidney
    kx, ky, krx, kry = X(90), Y(270), 85 * s, 36 * s
    c += f'<ellipse cx="{kx}" cy="{ky}" rx="{krx*1.2:.1f}" ry="{kry*1.45:.1f}" transform="rotate(-6 {kx} {ky})" fill="#b2b2b2"/>'
    c += f'<ellipse cx="{kx}" cy="{ky}" rx="{krx:.1f}" ry="{kry:.1f}" transform="rotate(-6 {kx} {ky})" fill="#5e5e5e"/>'
    c += f'<ellipse cx="{kx}" cy="{ky}" rx="{krx*.55:.1f}" ry="{kry*.32:.1f}" transform="rotate(-6 {kx} {ky})" fill="#d6d6d6"/>'
    # stomach/colon gas shadow on the right
    c += f'<path d="{sector_path(cx, ay, r0 + 110*s, r1 + 20, 0, 30, 50)}" fill="#050505" opacity=".85" filter="url(#{pfx}-soft3)"/>'
    c += f'<path d="{sector_path(cx, ay, r0 + 104*s, r0 + 112*s, 0, 30, 46)}" fill="#efefef"/>'
    c += near_field(cx, ay, r0, 60)
    return c


def pelvis_content(cx, ay, r0, r1, pfx, fluid_class='', fluid=True):
    """Sagittal suprapubic view (male), head on screen left: anechoic bladder in the near field with
    posterior enhancement; fluid collects behind/above the bladder (rectovesical pouch)."""
    s = (r1 - r0) / 300.0
    def X(u): return cx + u * s
    def Y(v): return ay + r0 + v * s
    c = f'<path d="{sector_path(cx, ay, r0, r1, 60)}" fill="#585858"/>'
    # bowel loops above (left): bright gas with shadows
    for u, v in [(-150, 70), (-110, 110)]:
        c += f'<ellipse cx="{X(u)}" cy="{Y(v)}" rx="{30*s:.1f}" ry="{14*s:.1f}" fill="#e6e6e6"/>'
    c += f'<path d="{sector_path(cx, ay, r0 + 120*s, r1 + 20, 0, -60, -32)}" fill="#0a0a0a" opacity=".75" filter="url(#{pfx}-soft3)"/>'
    # posterior enhancement band behind bladder
    c += f'<path d="M{X(-70)} {Y(170)} L{X(120)} {Y(170)} L{X(170)} {Y(320)} L{X(-110)} {Y(320)} Z" fill="#7a7a7a"/>'
    # bladder (bright wall + anechoic lumen)
    c += (f'<path d="M{X(-90)} {Y(70)} Q{X(20)} {Y(40)} {X(120)} {Y(75)} Q{X(150)} {Y(130)} {X(95)} {Y(175)} Q{X(10)} {Y(190)} {X(-70)} {Y(160)} Q{X(-110)} {Y(110)} {X(-90)} {Y(70)} Z" fill="#dddddd"/>'
          f'<path d="M{X(-82)} {Y(76)} Q{X(20)} {Y(48)} {X(114)} {Y(80)} Q{X(140)} {Y(130)} {X(90)} {Y(168)} Q{X(10)} {Y(182)} {X(-64)} {Y(154)} Q{X(-100)} {Y(110)} {X(-82)} {Y(76)} Z" fill="#050505"/>')
    # prostate / seminal vesicles (hypoechoic) posterior-inferior
    c += f'<ellipse cx="{X(120)}" cy="{Y(215)}" rx="{40*s:.1f}" ry="{26*s:.1f}" fill="#3e3e3e"/>'
    c += f'<ellipse cx="{X(60)}" cy="{Y(200)}" rx="{34*s:.1f}" ry="{9*s:.1f}" transform="rotate(-12 {X(60)} {Y(200)})" fill="#333"/>'
    # rectum deep
    c += f'<path d="M{X(-140)} {Y(255)} Q{X(20)} {Y(240)} {X(170)} {Y(275)}" stroke="#bdbdbd" stroke-width="{9*s:.1f}" fill="none"/>'
    if fluid:
        c += (f'<path class="{fluid_class}" d="M{X(-120)} {Y(150)} Q{X(-110)} {Y(190)} {X(-40)} {Y(215)} Q{X(20)} {Y(225)} {X(40)} {Y(205)} '
              f'Q{X(0)} {Y(196)} {X(-50)} {Y(178)} Q{X(-95)} {Y(160)} {X(-120)} {Y(150)} Z" fill="#000"/>')
    c += near_field(cx, ay, r0, 60)
    return c


def cardiac_content(cx, ay, r0, r1, pfx, effusion=False, fluid_class=''):
    """Subxiphoid (subcostal) four-chamber-like view through the left lobe of the liver.
    Liver in the near field; right ventricle nearest, then the left ventricle; bright pericardium."""
    s = (r1 - r0) / 300.0
    def X(u): return cx + u * s
    def Y(v): return ay + r0 + v * s
    c = f'<path d="{sector_path(cx, ay, r0, r1, 60)}" fill="#3e3e3e"/>'
    c += f'<path d="M{X(-300)} {Y(30)} L{X(300)} {Y(30)} L{X(300)} {Y(70)} Q{X(0)} {Y(120)} {X(-300)} {Y(110)} Z" fill="#8a8a8a"/>'
    # pericardium (bright) and heart outline
    hx, hy = X(30), Y(185)
    c += f'<ellipse cx="{hx}" cy="{hy}" rx="{150*s:.1f}" ry="{92*s:.1f}" transform="rotate(-18 {hx} {hy})" fill="#e8e8e8"/>'
    if effusion:
        c += f'<ellipse class="{fluid_class}" cx="{hx}" cy="{hy}" rx="{144*s:.1f}" ry="{86*s:.1f}" transform="rotate(-18 {hx} {hy})" fill="#000"/>'
    c += f'<ellipse cx="{hx}" cy="{hy}" rx="{136*s:.1f}" ry="{80*s:.1f}" transform="rotate(-18 {hx} {hy})" fill="#6e6e6e"/>'
    # chambers (blood = dark), septum and valves
    c += (f'<g transform="rotate(-18 {hx} {hy})">'
          f'<ellipse cx="{hx-55*s:.1f}" cy="{hy-32*s:.1f}" rx="{55*s:.1f}" ry="{26*s:.1f}" fill="#0d0d0d"/>'   # RV
          f'<ellipse cx="{hx+30*s:.1f}" cy="{hy+22*s:.1f}" rx="{62*s:.1f}" ry="{34*s:.1f}" fill="#0d0d0d"/>'   # LV
          f'<ellipse cx="{hx-75*s:.1f}" cy="{hy+30*s:.1f}" rx="{34*s:.1f}" ry="{24*s:.1f}" fill="#111"/>'      # RA
          f'<ellipse cx="{hx+105*s:.1f}" cy="{hy-15*s:.1f}" rx="{28*s:.1f}" ry="{22*s:.1f}" fill="#111"/>'     # LA
          f'<path d="M{hx-40*s:.1f} {hy+2*s:.1f} L{hx+40*s:.1f} {hy-18*s:.1f}" stroke="#9a9a9a" stroke-width="{7*s:.1f}"/>'
          '</g>')
    # beating: scale the heart group slightly
    c += near_field(cx, ay, r0, 60)
    return c
