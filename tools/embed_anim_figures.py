"""Embed the animated figures into the course (docs/index.html) as data-URI images.
Run from repo root after regenerating figures:  python3 tools/embed_anim_figures.py"""
import base64, re
p = 'docs/index.html'; s = open(p).read()
s = re.sub(r'<figure class="anim"[^>]*>.*?</figure>\n', '', s, flags=re.S)
FIGS = {
 'physiology': [('fig9_shock_monitor', 'Animated: the monitor during progressive blood loss. HR rises, pulse pressure narrows and reserve falls while systolic pressure holds until about 30% loss. Illustrative values.'),
                ('fig10_lethal_diamond', 'Animated: the lethal diamond. Hypothermia, acidosis, coagulopathy and low calcium each worsen bleeding, and bleeding worsens each.')],
 'ultrasound': [('fig5_pulse_echo_bmode', 'Animated: how the image is made. A pulse travels down, echoes return from each boundary, the A-mode trace builds, and the B-mode image fills in line by line. Blood is black because it has no internal reflectors.')],
 'efast': [('fig6_hemoperitoneum_spread', 'Animated: where blood goes after a splenic injury, and how each abdominal window turns positive in turn. Volumes illustrative.'),
           ('fig7_lung_sliding_mmode', 'Animated: lung sliding vs pneumothorax on B-mode and M-mode (seashore vs barcode).'),
           ('fig11_tamponade', 'Animated: cardiac tamponade. Blood fills the pericardial sac and the right ventricle collapses in diastole.')],
 'technology': [('fig8_robotic_efast_sequence', 'Animated concept: a robot arm carries the probe through the six eFAST windows under force control while the clinician supervises. Synthetic images.')],
}
css = 'figure.anim{margin:18px 0;padding:10px;background:#fff;border:1px solid var(--line,#dde3e8);border-radius:12px}figure.anim img{width:100%;height:auto;display:block}figure.anim figcaption{font-size:.86em;color:var(--mut,#56606a);margin-top:6px}\n'
if 'figure.anim{' not in s:
    s = s.replace('</style>', css + '</style>', 1)
for k, figs in FIGS.items():
    m = re.search(rf'<article class="lesson" id="L-{k}"[^>]*>', s)
    i = s.index('<section class="deep">', m.end())
    block = ''
    for name, cap in figs:
        b64 = base64.b64encode(open(f'figures/{name}.svg', 'rb').read()).decode()
        block += f'<figure class="anim" data-name="{name}"><img src="data:image/svg+xml;base64,{b64}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>\n'
    s = s[:i] + block + s[i:]
open(p, 'w').write(s)
print('embedded', sum(len(v) for v in FIGS.values()), 'figures')
