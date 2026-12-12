"""Fig. 11 (animated): cardiac tamponade — blood collecting in the pericardial sac, and what the
subxiphoid view shows (anechoic effusion, right-ventricular diastolic collapse).
Run: python3 tools/gen_fig11_tamponade.py
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import wrap, save, tbox
import us_render as U

W, H, T = 1200, 700, 12.0
b, defs = [], ''
GROW = (.08, .6)   # effusion grows during this fraction of the loop
COLL = (.45, .9)   # RV collapse visible
css = f'''
.f11-beat{{animation:f11-beat .9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 55%}}
@keyframes f11-beat{{0%,100%{{transform:scale(1)}}35%{{transform:scale(.955)}}}}
.f11-eff{{animation:f11-eff {T}s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 50%}}
@keyframes f11-eff{{0%,{GROW[0]*100:.0f}%{{transform:scale(.97);opacity:.0}}{GROW[0]*100+2:.0f}%{{opacity:1}}{GROW[1]*100:.0f}%,92%{{transform:scale(1.09);opacity:1}}100%{{transform:scale(1);opacity:0}}}}
.f11-rv{{animation:f11-rv .9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}}
@keyframes f11-rv{{0%,100%{{transform:scaleY(1)}}60%{{transform:scaleY(.35)}}}}
.f11-rvon{{animation:f11-on {T}s linear infinite}}
.f11-rvoff{{animation:f11-off {T}s linear infinite}}
@keyframes f11-on{{0%,{COLL[0]*100:.0f}%{{opacity:0}}{COLL[0]*100+1:.0f}%,{COLL[1]*100:.0f}%{{opacity:1}}{COLL[1]*100+1:.0f}%,100%{{opacity:0}}}}
@keyframes f11-off{{0%,{COLL[0]*100:.0f}%{{opacity:1}}{COLL[0]*100+1:.0f}%,{COLL[1]*100:.0f}%{{opacity:0}}{COLL[1]*100+1:.0f}%,100%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.f11-beat,.f11-eff,.f11-rv,.f11-rvon,.f11-rvoff{{animation:none}}}}
'''
b.append('<text x="30" y="38" class="h">Cardiac tamponade: a small, fast bleed can stop the heart filling</text>')
b.append('<text x="30" y="60" class="s">The fibrous pericardium does not stretch quickly. Pressure rises in the sac and the low-pressure right heart collapses first.</text>')

# ---------------- anatomical heart (anterior view; apex to the patient's left = viewer's right)
HX, HY = 320, 395
K = 0.78
i0 = len(b)
heart = (f'M{HX-120} {HY-112} C{HX-172} {HY-80} {HX-178} {HY+12} {HX-140} {HY+62} '
         f'C{HX-92} {HY+142} {HX+18} {HY+192} {HX+118} {HY+212} '
         f'C{HX+156} {HY+160} {HX+176} {HY+58} {HX+156} {HY-22} '
         f'C{HX+146} {HY-72} {HX+112} {HY-112} {HX+80} {HY-122} '
         f'L{HX+22} {HY-132} C{HX-22} {HY-142} {HX-82} {HY-140} {HX-120} {HY-112} Z')
def scaled(k): return f'translate({HX} {HY+30}) scale({k}) translate({-HX} {-HY-30})'
b.append(f'<g class="f11-eff"><path d="{heart}" transform="{scaled(1.07)}" fill="url(#f11-blood)" stroke="#6b0010" stroke-width="1.2"/></g>')
b.append(f'<path d="{heart}" transform="{scaled(1.2)}" fill="none" stroke="#e3cfa6" stroke-width="6"/>')
b.append(f'<path d="{heart}" transform="{scaled(1.2)}" fill="none" stroke="#c9b083" stroke-width="1"/>')
# great vessels (behind the heart outline top)
b.append(f'<path d="M{HX-112} {HY-118} L{HX-112} {HY-250}" stroke="#2f4f9a" stroke-width="34" stroke-linecap="round"/>'
         f'<path d="M{HX-120} {HY-130} L{HX-120} {HY-245}" stroke="#7d98da" stroke-width="6" opacity=".5"/>')
b.append(f'<path d="M{HX-20} {HY-130} C{HX-30} {HY-220} {HX+30} {HY-275} {HX+100} {HY-262} C{HX+150} {HY-252} {HX+170} {HY-215} {HX+168} {HY-170}" stroke="#c4202f" stroke-width="36" fill="none" stroke-linecap="round"/>'
         f'<path d="M{HX-28} {HY-140} C{HX-34} {HY-215} {HX+28} {HY-266} {HX+98} {HY-254}" stroke="#ff8f98" stroke-width="7" fill="none" opacity=".45"/>'
         f'<path d="M{HX+30} {HY-262} l-6 -40 M{HX+70} {HY-268} l2 -40 M{HX+108} {HY-262} l12 -36" stroke="#c4202f" stroke-width="12" stroke-linecap="round"/>')
b.append(f'<path d="M{HX+30} {HY-128} C{HX+40} {HY-180} {HX+70} {HY-205} {HX+110} {HY-205} M{HX+60} {HY-195} C{HX+40} {HY-215} {HX+0} {HY-220} {HX-40} {HY-205}" stroke="#6a5bb5" stroke-width="28" fill="none" stroke-linecap="round"/>')
# heart body (beating)
b.append(f'<g class="f11-beat"><path d="{heart}" fill="url(#f11-heart)" stroke="#5a1410" stroke-width="1.5"/>'
         # right atrium shading + auricle, left auricle
         f'<path d="M{HX-120} {HY-112} C{HX-172} {HY-80} {HX-178} {HY+12} {HX-140} {HY+62} C{HX-120} {HY+20} {HX-110} {HY-40} {HX-80} {HY-104} Z" fill="#b0463d" opacity=".55"/>'
         f'<path d="M{HX-112} {HY-108} C{HX-150} {HY-120} {HX-160} {HY-90} {HX-138} {HY-74} Z" fill="#c7584b" stroke="#6d1c17"/>'
         f'<path d="M{HX+108} {HY-108} C{HX+150} {HY-104} {HX+160} {HY-70} {HX+138} {HY-56} C{HX+124} {HY-70} {HX+116} {HY-86} {HX+108} {HY-108} Z" fill="#9c3a32" stroke="#5a1410"/>'
         # coronary grooves with fat
         f'<path d="M{HX+28} {HY-124} C{HX+30} {HY-40} {HX+60} {HY+90} {HX+112} {HY+200}" stroke="#e7b24f" stroke-width="9" fill="none" opacity=".9"/>'
         f'<path d="M{HX+28} {HY-124} C{HX+30} {HY-40} {HX+60} {HY+90} {HX+112} {HY+200}" stroke="#a8322a" stroke-width="2.5" fill="none"/>'
         f'<path d="M{HX-82} {HY-104} C{HX-112} {HY-40} {HX-110} {HY+30} {HX-96} {HY+108}" stroke="#e7b24f" stroke-width="8" fill="none" opacity=".85"/>'
         f'<path d="M{HX-82} {HY-104} C{HX-112} {HY-40} {HX-110} {HY+30} {HX-96} {HY+108}" stroke="#a8322a" stroke-width="2.2" fill="none"/>'
         f'<path d="M{HX-60} {HY-120} C{HX-20} {HY-128} {HX+20} {HY-110} {HX+60} {HY-90}" stroke="#fff" stroke-width="9" fill="none" opacity=".16" stroke-linecap="round"/></g>')
b[i0:] = [f'<g transform="translate({HX} {HY}) scale({K}) translate({-HX} {-HY})">' + ''.join(b[i0:]) + '</g>']
def lab(px, py, tx, ty, t, s='', anchor='start'):
    dx = 6 if anchor == 'start' else -6
    px = HX + (px - HX) * K; py = HY + (py - HY) * K
    return (f'<path d="M{px} {py} L{tx} {ty}" stroke="#56606a"/><circle cx="{px}" cy="{py}" r="2.5" fill="#56606a"/>'
            f'<text x="{tx+dx}" y="{ty+4}" text-anchor="{anchor}" class="t" style="font-size:13.5px">{t}</text>'
            + (f'<text x="{tx+dx}" y="{ty+19}" text-anchor="{anchor}" class="s" style="font-size:11.5px">{s}</text>' if s else ''))
L0, R0 = 180, 470
b.append(lab(HX-112, HY-215, L0, HY-215, 'Superior vena cava', '', 'end'))
b.append(lab(HX-140, HY-20, L0, HY-40, 'Right atrium', '', 'end'))
b.append(lab(HX-30, HY+60, L0, HY+70, 'Right ventricle', 'thin wall, low pressure', 'end'))
b.append(lab(HX-150, HY+112, L0, HY+170, 'Pericardium', 'stiff, does not stretch fast', 'end'))
b.append(lab(HX+140, HY-232, R0, HY-250, 'Aorta', '', 'start'))
b.append(lab(HX+100, HY-205, R0, HY-200, 'Pulmonary trunk', '', 'start'))
b.append(lab(HX+130, HY+40, R0, HY+30, 'Left ventricle', '', 'start'))
b.append(lab(HX+170, HY+150, R0, HY+150, 'Blood in the sac', '(effusion) collecting', 'start'))
# ---------------- ultrasound (subxiphoid), effusion + RV collapse
PX, PY = 650, 92
b.append(tbox(PX, PY, 530, 430, '#14181b', '#14181b', 14))
b.append(f'<text x="{PX+16}" y="{PY+24}" class="k" style="fill:#cfd8de">SUBXIPHOID VIEW (SYNTHETIC)</text>')
cx, ay, r0, r1, a = PX + 270, PY + 34, 16, 360, 38
s = (r1 - r0) / 300
def Xu(u): return cx + u * s
def Yu(v): return ay + r0 + v * s
c = f'<path d="{U.sector_path(cx, ay, r0, r1, 60)}" fill="#3e3e3e"/>'
c += f'<path d="M{Xu(-300)} {Yu(30)} L{Xu(300)} {Yu(30)} L{Xu(300)} {Yu(70)} Q{Xu(0)} {Yu(120)} {Xu(-300)} {Yu(110)} Z" fill="#8a8a8a"/>'
hx, hy = Xu(30), Yu(185)
c += f'<g transform="rotate(-18 {hx} {hy})">'
c += f'<ellipse cx="{hx}" cy="{hy}" rx="{150*s:.1f}" ry="{92*s:.1f}" fill="#e8e8e8" class="f11-eff" style="animation-name:f11-peri"/>'
c += f'<ellipse cx="{hx}" cy="{hy}" rx="{140*s:.1f}" ry="{84*s:.1f}" fill="#000" class="f11-eff"/>'
c += f'<ellipse cx="{hx}" cy="{hy}" rx="{136*s:.1f}" ry="{80*s:.1f}" fill="#6e6e6e"/>'
c += (f'<ellipse cx="{hx-55*s:.1f}" cy="{hy-32*s:.1f}" rx="{55*s:.1f}" ry="{26*s:.1f}" fill="#0d0d0d" class="f11-rvoff"/>'
      f'<g class="f11-rvon" opacity="0"><ellipse cx="{hx-55*s:.1f}" cy="{hy-32*s:.1f}" rx="{55*s:.1f}" ry="{26*s:.1f}" fill="#0d0d0d" class="f11-rv"/></g>'
      f'<ellipse cx="{hx+30*s:.1f}" cy="{hy+22*s:.1f}" rx="{62*s:.1f}" ry="{34*s:.1f}" fill="#0d0d0d"/>'
      f'<ellipse cx="{hx-75*s:.1f}" cy="{hy+30*s:.1f}" rx="{34*s:.1f}" ry="{24*s:.1f}" fill="#111"/>'
      f'<ellipse cx="{hx+105*s:.1f}" cy="{hy-15*s:.1f}" rx="{28*s:.1f}" ry="{22*s:.1f}" fill="#111"/>'
      f'<path d="M{hx-40*s:.1f} {hy+2*s:.1f} L{hx+40*s:.1f} {hy-18*s:.1f}" stroke="#9a9a9a" stroke-width="{7*s:.1f}"/></g>')
c += U.near_field(cx, ay, r0, 60)
defs += U.common_defs('f11u', cx, ay, r1, seed=17)
clip, body = U.frame('f11u', cx, ay, r0, r1, a, c, depth_cm=20)
defs += clip
b.append(body)
css += f'@keyframes f11-peri{{0%,{GROW[0]*100:.0f}%{{transform:scale(1)}}{GROW[1]*100:.0f}%,92%{{transform:scale(1.1)}}100%{{transform:scale(1)}}}}'
def ul(x, y, t, anc='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anc}" class="w" style="font-size:11.5px;paint-order:stroke;stroke:#000;stroke-width:3px">{t}</text>'
b.append(ul(Xu(-150), Yu(60), 'liver (acoustic window)'))
b.append(ul(Xu(-120), Yu(150), 'RV'))
b.append(ul(Xu(60), Yu(225), 'LV'))
b.append(ul(Xu(-175), Yu(262), 'black rim = effusion'))
b.append(f'<g class="f11-rvon" opacity="0"><text x="{PX+16}" y="{PY+410}" class="t" style="fill:#ff8a92;font-size:13px">Right ventricle collapses in diastole → tamponade physiology</text></g>')

# ---------------- key facts
FY = 540
b.append(tbox(650, FY, 530, 150, '#f6f8f9', '#d5dce1', 12))
b.append(f'<text x="666" y="{FY+24}" class="k">WHAT TO REMEMBER</text>')
facts = ['Normal sac holds only a small amount of fluid; size alone does not define tamponade',
         'Fast-collecting blood is dangerous even when small; clotted blood can look grey, not black',
         'Signs: RA systolic collapse, RV diastolic collapse, plethoric IVC',
         'Penetrating wound near the heart: scan the heart first; a torn pericardium can drain into',
         'the chest and give a false-negative view. Treatment: surgical drainage / repair.']
for i, f in enumerate(facts):
    b.append(f'<text x="666" y="{FY+48+i*19}" class="s" style="font-size:11.5px;fill:#151a1e">{"• " if i != 4 else "  "}{f}</text>')
b.append(f'<text x="40" y="{FY+140}" class="s" style="font-size:11.5px">Loop: effusion collects → sac pressure rises → the right ventricle is squeezed in diastole.</text>')

defs += ('<radialGradient id="f11-heart" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#d9645a"/><stop offset=".6" stop-color="#a8382f"/><stop offset="1" stop-color="#6d1c17"/></radialGradient>'
         '<radialGradient id="f11-blood" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#7c0a14"/><stop offset="1" stop-color="#c81e2c"/></radialGradient>')
svg = wrap(W, H, 'Cardiac tamponade: pericardial blood and right-ventricular collapse', css, ''.join(b), defs)
save('fig11_tamponade', svg, W, H, t_png=T * .7)
