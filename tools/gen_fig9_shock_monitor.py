"""Fig. 9 (animated): compensated to decompensated hemorrhagic shock — the monitor and the curves.

Left: a bedside monitor whose numbers, ECG rate and arterial waveform change as blood loss rises
(stepwise, five stages). Right: heart rate, systolic pressure, pulse pressure and compensatory reserve
plotted against % blood volume lost, revealed by a moving cursor over the ATLS class bands.
Values are illustrative teaching trends, not patient data. Run: python3 tools/gen_fig9_shock_monitor.py
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from anim_common import wrap, save, tbox

W, H, T = 1240, 700, 16.0
SWEEP = 12.5  # seconds for cursor 0 -> 45 %
b, defs = [], ''
# stage table: loss %, HR, SBP, DBP, RR, reserve, mental state, skin
ST = [(0, 76, 122, 80, 14, 100, 'calm', 'warm, pink'),
      (12, 92, 120, 84, 18, 72, 'slightly anxious', 'normal'),
      (24, 112, 116, 92, 24, 42, 'anxious', 'cool, pale'),
      (35, 132, 90, 66, 32, 18, 'confused', 'cold, clammy'),
      (44, 150, 68, 50, 38, 4, 'lethargic', 'mottled')]
def t_of(loss): return loss / 45 * SWEEP
spans = []
for i, s in enumerate(ST):
    a = 0 if i == 0 else t_of((ST[i-1][0] + s[0]) / 2)
    bb = T if i == len(ST) - 1 else t_of((s[0] + ST[i+1][0]) / 2)
    spans.append((a, bb))
def vis(a, bb):
    pts = [(0, 1 if a == 0 else 0)]
    if a > 0: pts += [(a / T - .0005, 0), (a / T, 1)]
    if bb < T: pts += [(bb / T, 1), (bb / T + .0005, 0)]
    pts += [(1, 1 if bb >= T else 0)]
    # stage 0 also reappears at the very end? keep simple: loop restarts at stage 0
    return ';'.join(str(v) for _, v in pts), ';'.join(f'{k:.4f}' for k, _ in pts)

# ---------------- monitor
MX, MY, MW, MH = 30, 84, 560, 520
b.append(tbox(MX - 8, MY - 8, MW + 16, MH + 16, '#2b3237', '#2b3237', 18))
b.append(tbox(MX, MY, MW, MH, '#05090b', '#05090b', 10))
b.append(f'<text x="{MX+14}" y="{MY+22}" style="font:700 12px Helvetica,Arial;fill:#6f8794;letter-spacing:.08em">BEDSIDE MONITOR · TRAUMA BAY 1</text>')
# waveform rows
def ecg_path(x0, y0, w, beats):
    d = f'M{x0} {y0}'
    seg = w / beats
    for k in range(beats):
        x = x0 + k * seg
        d += (f' L{x+seg*.30:.1f} {y0} L{x+seg*.34:.1f} {y0-6} L{x+seg*.38:.1f} {y0} L{x+seg*.45:.1f} {y0} '
              f'L{x+seg*.48:.1f} {y0+8} L{x+seg*.52:.1f} {y0-46} L{x+seg*.56:.1f} {y0+14} L{x+seg*.60:.1f} {y0} '
              f'L{x+seg*.72:.1f} {y0} Q{x+seg*.80:.1f} {y0-14} {x+seg*.88:.1f} {y0} L{x+seg:.1f} {y0}')
    return d
def art_path(x0, y0, w, beats, sbp, dbp, scale=.9):
    ys, yd = y0 - (sbp - 40) * scale, y0 - (dbp - 40) * scale
    d = f'M{x0} {yd:.1f}'
    seg = w / beats
    notch = yd + (ys - yd) * .45
    for k in range(beats):
        x = x0 + k * seg
        d += (f' C{x+seg*.05:.1f} {yd:.1f} {x+seg*.08:.1f} {ys:.1f} {x+seg*.16:.1f} {ys:.1f}'
              f' C{x+seg*.24:.1f} {ys:.1f} {x+seg*.3:.1f} {notch:.1f} {x+seg*.34:.1f} {notch+3:.1f}'
              f' C{x+seg*.38:.1f} {notch-4:.1f} {x+seg*.42:.1f} {notch-2:.1f} {x+seg*.5:.1f} {notch+(yd-notch)*.4:.1f}'
              f' C{x+seg*.7:.1f} {yd-2:.1f} {x+seg*.9:.1f} {yd:.1f} {x+seg:.1f} {yd:.1f}')
    return d
def pleth_path(x0, y0, w, beats, amp):
    d = f'M{x0} {y0}'
    seg = w / beats
    for k in range(beats):
        x = x0 + k * seg
        d += f' C{x+seg*.1:.1f} {y0:.1f} {x+seg*.15:.1f} {y0-amp:.1f} {x+seg*.28:.1f} {y0-amp:.1f} C{x+seg*.45:.1f} {y0-amp:.1f} {x+seg*.6:.1f} {y0-amp*.35:.1f} {x+seg:.1f} {y0:.1f}'
    return d
WX, WW = MX + 16, 340
rows = [('ECG II', '#38e07b', MY + 110), ('ART (arterial line)', '#ff4d5e', MY + 250), ('PLETH (SpO₂)', '#3fd0ff', MY + 360)]
css = '.f9-scroll{animation:f9-scroll 2.5s linear infinite}@keyframes f9-scroll{from{transform:translateX(0)}to{transform:translateX(-340px)}}'
for i, (st, sp) in enumerate(zip(ST, spans)):
    loss, hr, sbp, dbp, rr, res, ment, skin = st
    beats = max(2, round(hr / 60 * 2.5))  # beats in 2.5 s window
    v, k = vis(*sp)
    g = f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{v}" keyTimes="{k}" dur="{T}s" repeatCount="indefinite" calcMode="discrete"/>'
    g += f'<g clip-path="url(#f9-wclip)"><g class="f9-scroll">'
    for off in (0, WW):
        g += f'<path d="{ecg_path(WX+off, rows[0][2], WW, beats)}" stroke="#38e07b" stroke-width="2" fill="none"/>'
        g += f'<path d="{art_path(WX+off, rows[1][2], WW, beats, sbp, dbp)}" stroke="#ff4d5e" stroke-width="2.2" fill="none"/>'
        g += f'<path d="{pleth_path(WX+off, rows[2][2], WW, beats, max(8, 40 * res / 100 + 6))}" stroke="#3fd0ff" stroke-width="2" fill="none"/>'
    g += '</g></g>'
    # numbers
    NX = MX + 380
    g += (f'<text x="{NX}" y="{MY+70}" style="font:700 12px Helvetica,Arial;fill:#38e07b">HR</text>'
          f'<text x="{NX+160}" y="{MY+118}" text-anchor="end" style="font:700 54px Helvetica,Arial;fill:#38e07b">{hr}</text>'
          f'<text x="{NX}" y="{MY+190}" style="font:700 12px Helvetica,Arial;fill:#ff4d5e">ART mmHg</text>'
          f'<text x="{NX+160}" y="{MY+236}" text-anchor="end" style="font:700 40px Helvetica,Arial;fill:#ff4d5e">{sbp}/{dbp}</text>'
          f'<text x="{NX+160}" y="{MY+258}" text-anchor="end" style="font:700 15px Helvetica,Arial;fill:#ff4d5e">MAP {round(dbp+(sbp-dbp)/3)} · PP {sbp-dbp}</text>'
          f'<text x="{NX}" y="{MY+300}" style="font:700 12px Helvetica,Arial;fill:#3fd0ff">SpO₂ %</text>'
          f'<text x="{NX+160}" y="{MY+342}" text-anchor="end" style="font:700 40px Helvetica,Arial;fill:#3fd0ff">{98 if res>15 else "--"}</text>'
          f'<text x="{NX}" y="{MY+380}" style="font:700 12px Helvetica,Arial;fill:#f2f2f2">RR</text>'
          f'<text x="{NX+160}" y="{MY+380}" text-anchor="end" style="font:700 22px Helvetica,Arial;fill:#f2f2f2">{rr}</text>')
    si = hr / sbp
    col = '#38e07b' if si < .9 else ('#ffd166' if si < 1.3 else '#ff4d5e')
    g += (f'<rect x="{MX+16}" y="{MY+410}" width="{MW-32}" height="94" rx="8" fill="#0d1519" stroke="#1d2a31"/>'
          f'<text x="{MX+30}" y="{MY+436}" style="font:700 12px Helvetica,Arial;fill:#6f8794">SHOCK INDEX</text>'
          f'<text x="{MX+30}" y="{MY+476}" style="font:700 34px Helvetica,Arial;fill:{col}">{si:.2f}</text>'
          f'<text x="{MX+200}" y="{MY+436}" style="font:700 12px Helvetica,Arial;fill:#6f8794">RESERVE (CONCEPT)</text>'
          f'<rect x="{MX+200}" y="{MY+452}" width="150" height="14" rx="7" fill="#1d2a31"/>'
          f'<rect x="{MX+200}" y="{MY+452}" width="{max(3,150*res/100):.0f}" height="14" rx="7" fill="{"#38e07b" if res>=60 else ("#ffd166" if res>=30 else "#ff4d5e")}"/>'
          f'<text x="{MX+360}" y="{MY+465}" style="font:700 14px Helvetica,Arial;fill:#f2f2f2">{res}%</text>'
          f'<text x="{MX+200}" y="{MY+492}" style="font:12px Helvetica,Arial;fill:#9fb0bb">Patient: {ment} · skin {skin}</text>')
    g += '</g>'
    b.append(g)
for name, col, y in rows:
    b.append(f'<text x="{MX+16}" y="{y-64 if name.startswith("ECG") else y-90 if name.startswith("ART") else y-48}" style="font:700 11px Helvetica,Arial;fill:{col}">{name}</text>')
defs += f'<clipPath id="f9-wclip"><rect x="{WX}" y="{MY+30}" width="{WW}" height="370"/></clipPath>'

# ---------------- chart
CX0, CY0, CW, CH = 670, 110, 400, 400
b.append(f'<text x="{CX0}" y="{CY0-24}" class="k">ILLUSTRATIVE TRENDS vs BLOOD VOLUME LOST</text>')
def X(loss): return CX0 + loss / 45 * CW
bands = [(0, 15, 'I', '#eef7f1'), (15, 30, 'II', '#fdf8e8'), (30, 40, 'III', '#fdf0e6'), (40, 45, 'IV', '#fbe7e8')]
for a, bb, nm, col in bands:
    b.append(f'<rect x="{X(a):.1f}" y="{CY0}" width="{X(bb)-X(a):.1f}" height="{CH}" fill="{col}"/>')
    b.append(f'<text x="{(X(a)+X(bb))/2:.1f}" y="{CY0+18}" text-anchor="middle" class="k">CLASS {nm}</text>')
b.append(f'<path d="M{CX0} {CY0+CH} H{CX0+CW}" stroke="#56606a"/>')
for l in range(0, 46, 5):
    b.append(f'<path d="M{X(l):.1f} {CY0+CH} v5" stroke="#56606a"/><text x="{X(l):.1f}" y="{CY0+CH+20}" text-anchor="middle" class="s" style="font-size:11px">{l}%</text>')
b.append(f'<text x="{CX0+CW/2}" y="{CY0+CH+42}" text-anchor="middle" class="s">blood volume lost (adult)</text>')
# series: normalised 0..1 heights
def curve(vals, lo, hi):
    pts = []
    for loss in range(0, 46):
        # piecewise-linear through stage points
        for (l0, v0), (l1, v1) in zip(vals, vals[1:]):
            if l0 <= loss <= l1:
                v = v0 + (v1 - v0) * (loss - l0) / (l1 - l0); break
        y = CY0 + 30 + (1 - (v - lo) / (hi - lo)) * (CH - 40)
        pts.append((X(loss), y))
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), pts
series = [
    ('Heart rate', '#1f7a4a', [(s[0], s[1]) for s in ST], 60, 160),
    ('Systolic BP', '#a3122a', [(s[0], s[2]) for s in ST], 60, 160),
    ('Pulse pressure', '#d9822b', [(s[0], s[2] - s[3]) for s in ST], 0, 100),
    ('Compensatory reserve', '#2a8aa8', [(s[0], s[5]) for s in ST], 0, 110),
]
ends = []
for name, col, vals, lo, hi in series:
    d, pts = curve(vals, lo, hi)
    ends.append(pts[-1][1])
order = sorted(range(len(ends)), key=lambda i: ends[i])
adj = ends[:]
for j in range(1, len(order)):
    if adj[order[j]] - adj[order[j-1]] < 16: adj[order[j]] = adj[order[j-1]] + 16
for idx, (name, col, vals, lo, hi) in enumerate(series):
    d, pts = curve(vals, lo, hi)
    b.append(f'<path d="{d}" stroke="{col}" stroke-width="2" fill="none" opacity=".18"/>')
    b.append(f'<path d="{d}" stroke="{col}" stroke-width="3.2" fill="none" clip-path="url(#f9-rev)"/>')
    lx, ly = pts[-1][0], adj[idx]
    b.append(f'<text x="{lx+8:.1f}" y="{ly+4:.1f}" class="t" style="font-size:12.5px;fill:{col}">{name}</text>')
defs += (f'<clipPath id="f9-rev"><rect x="{CX0}" y="{CY0}" width="0" height="{CH}">'
         f'<animate attributeName="width" values="0;{CW};{CW};0" keyTimes="0;{SWEEP/T:.4f};.985;1" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>')
b.append(f'<g><path d="M{CX0} {CY0} V{CY0+CH}" stroke="#151a1e" stroke-width="1.5" stroke-dasharray="4 3"/>'
         f'<animateTransform attributeName="transform" type="translate" values="0 0;{CW} 0;{CW} 0;0 0" keyTimes="0;{SWEEP/T:.4f};.985;1" dur="{T}s" repeatCount="indefinite"/></g>')
# annotations
b.append(f'<path d="M{X(15):.1f} {CY0+CH-70} C{X(20):.1f} {CY0+CH-120} {X(25):.1f} {CY0+CH-120} {X(28):.1f} {CY0+CH-150}" stroke="#56606a" fill="none" marker-end="url(#f9-a)"/>')
b.append(f'<text x="{X(1):.1f}" y="{CY0+CH-52}" class="s" style="font-size:11.5px;fill:#151a1e">SBP holds while HR rises and</text>')
b.append(f'<text x="{X(1):.1f}" y="{CY0+CH-36}" class="s" style="font-size:11.5px;fill:#151a1e">pulse pressure narrows: compensated shock</text>')
b.append(f'<text x="{X(31):.1f}" y="{CY0+CH-14}" class="s" style="font-size:11.5px;fill:#a3122a">SBP falls late (~30%)</text>')
defs += '<marker id="f9-a" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#56606a"/></marker>'

b.append('<text x="30" y="38" class="h">How bleeding shows on the monitor: compensation, then collapse</text>')
b.append('<text x="30" y="60" class="s">Illustrative values for a healthy adult; real patients vary (age, beta-blockers, pain, head injury, pregnancy). Reserve shown as a concept (Convertino zones ≥60 / 30–59 / &lt;30%).</text>')
b.append(f'<text x="{CX0}" y="{CY0+CH+70}" class="s" style="font-size:11.5px">Each curve has its own vertical scale. Stages follow the ATLS teaching classes; numbers are approximations.</text>')
css += '@media (prefers-reduced-motion:reduce){.f9-scroll{animation:none}}'
svg = wrap(W, H, 'Hemorrhagic shock on the monitor: compensated to decompensated', css, ''.join(b), defs)
save('fig9_shock_monitor', svg, W, H, t_png=t_of(26))
