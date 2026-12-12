"""Convert the course (docs/index.html) into Markdown chapters in knowledge/.

Interactive parts are replaced by their underlying content (tables from data/course_data.json),
figures are linked from figures/, and quizzes become self-check questions with hidden answers.
Run from the repository root after tools/extract_data.js:
    node tools/extract_data.js docs/index.html data/course_data.json
    python3 tools/build_knowledge.py
"""
import json, os, re
from bs4 import BeautifulSoup
from markdownify import markdownify as md

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(ROOT, 'docs', 'index.html')).read()
data = json.load(open(os.path.join(ROOT, 'data', 'course_data.json')))
OUT = os.path.join(ROOT, 'knowledge'); os.makedirs(OUT, exist_ok=True)
soup = BeautifulSoup(html, 'html.parser')

def table(headers, rows):
    esc = lambda x: str(x).replace('|', '\\|').replace('\n', ' ')
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '|' + '---|' * len(headers)] +
                     ['| ' + ' | '.join(esc(c) for c in r) + ' |' for r in rows]) + '\n'

def fig(name, alt, width=None):
    w = f' width="{width}"' if width else ''
    return f'\n<p align="center"><img src="../figures/{name}.png" alt="{alt}"{w}></p>\n'

def quiz(key):
    qs = data['Q'].get(key)
    if not qs: return ''
    out = ['\n## Self-check\n']
    for i, (q, opts, ans, why) in enumerate(qs, 1):
        out.append(f'**{i}. {q}**\n')
        out += [f'- {chr(97+j)}) {o}' for j, o in enumerate(opts)]
        out.append(f'\n<details><summary>Answer</summary>\n\n**{chr(97+ans)}) {opts[ans]}.** {why}\n\n</details>\n')
    return '\n'.join(out)

# ---- content that lives in JavaScript, rendered as Markdown ----
cls = data['cls']
shock_tbl = table(['', *[f'Class {c["c"]}' for c in cls]], [
    ['Blood loss (% volume)', '< 15%', '15–30%', '30–40%', '> 40%'],
    ['Blood loss (70 kg adult)', *[c['ml'] for c in cls]], ['Heart rate /min', *[c['hr'] for c in cls]],
    ['Blood pressure', *[c['bp'] for c in cls]], ['Pulse pressure', *[c['pp'] for c in cls]],
    ['Respiratory rate /min', *[c['rr'] for c in cls]], ['Urine output', *[c['uo'] for c in cls]],
    ['Mental state', *[c['cns'] for c in cls]], ['Base deficit (mEq/L)', *[c['bd'] for c in cls]],
    ['Blood products', *[c['bl'] for c in cls]]])
steps_md = '\n'.join(f'### {s["t"]}: {s["h"]}\n\n' + '\n'.join(f'- {a}' for a in s['a']) +
                     f'\n\n> **Team leader\'s reasoning:** {s["th"]}\n' for s in data['steps'])
win_md = '\n'.join(f'### {w["n"]}. {w["t"]}\n\n' + table(['', ''], [['Looking for', w['q']], ['Probe', w['probe']], ['Normal', w['norm']],
                    ['Positive', w['pos']], ['Pitfalls', w['pit']], ['Clinical action', w['act']]]) for w in data['wins'])
lab = {'s': 'Stable', 'u': 'Unstable', 'n': 'negative eFAST', 'p': 'positive abdominal eFAST', 't': 'positive thoracic eFAST', 'c': 'pericardial fluid'}
dm_md = table(['Situation', 'Next step', 'Reasoning'], [[f'{lab[k[0]]}, {lab[k[1]]}', v[0], v[1]] for k, v in data['dmap'].items()])
cases_md = ''
for c in data['cases']:
    cases_md += f'\n### Case: {c["n"]}\n'
    for k, s in enumerate(c['st'], 1):
        right = [o for o in s['o'] if o[1]][0]
        cases_md += (f'\n**Stage {k}.** {s["s"]}\n\n`' + '` · `'.join(s['v']) + f'`\n\n*Question:* {s["q"]}\n\n' +
                     '\n'.join(f'- {o[0]}' for o in s['o']) +
                     f'\n\n<details><summary>Answer and reasoning</summary>\n\n**{right[0]}.** {right[2]}\n\n' +
                     ''.join(f'*Why not "{o[0]}":* {o[2]}\n\n' for o in s['o'] if not o[1]) + '</details>\n')

INJECT = {  # (selector text to replace, markdown)
    'why': [('#__body5', fig('fig2_body_anterior', 'Full-body anterior view', 300))],
    'physiology': [('#curve', ''), ('#clsTbl', '\n' + shock_tbl), ('circ', fig('fig3_circulation_control_loop', 'Circulation as a control loop', 760)),
                   ('.mon', '\n> *Interactive monitor in the web course:* drag blood loss from 0–45% to see heart rate, SBP, shock index and reserve change.\n')],
    'team': [('#stepBox', '\n' + steps_md)],
    'ultrasound': [('#pe', fig('fig4_probe_cross_section', 'Probe and beam through Morison\'s pouch', 760))],
    'efast': [('.ex', fig('fig1_efast_windows_labelled', 'eFAST windows', 820) + '\n' + win_md)],
    'decisions': [('#dOut', '\n' + dm_md)],
    'cases': [('#caseBox', cases_md)],
}

def clean(art, key):
    for fg in art.select('figure.anim'):
        cap = fg.figcaption.get_text(' ', strip=True) if fg.figcaption else ''
        rep = f'\n<p align="center"><img src="../figures/{fg["data-name"]}.svg" alt="{cap}" width="100%"></p>\n\n*{cap}*\n'
        fg.replace_with(BeautifulSoup(f'<div data-md="1">@@MD{len(MDS)}@@</div>', 'html.parser')); MDS.append(rep)
    for sel, rep in INJECT.get(key, []):
        if sel == 'circ': el = art.find('svg', attrs={'aria-label': re.compile('Animated isometric')})
        elif sel == '#__body5': el = art.find('svg', attrs={'aria-label': re.compile('five places')})
        else: el = art.select_one(sel)
        if el is not None:
            el.replace_with(BeautifulSoup(f'<div data-md="1">@@MD{len(MDS)}@@</div>', 'html.parser')); MDS.append(rep)
    for t in art.find_all(['svg', 'script', 'style', 'canvas', 'video', 'button', 'input', 'select', 'label']): t.decompose()
    for c in ['quiz', 'lnav', 'tl', 'hnav', 'opts', 'simbar', 'simg', 'abc', 'score', 'cs', 'us', 'tog', 'calc', 'alert', 'mg', 'slider']:
        for t in art.select('.' + c): t.decompose()
    for t in art.select('#lanes'): t.replace_with(BeautifulSoup('<p><em>Timeline chart: see the web course.</em></p>', 'html.parser'))
    return art

MDS = []
arts = soup.select('article.lesson')
index = ['# Knowledge base: trauma hemorrhage for engineers', '',
         'The full text of the course as Markdown, readable directly on GitHub. Interactive tools (monitor simulator, eFAST explorer, decision tool, robotic eFAST simulation) are in the web version, [`docs/index.html`](../docs/index.html).', '',
         '| # | Chapter | Time |', '|---|---|---|']
for n, art in enumerate(arts, 1):
    key, title, mins = art['data-k'], art['data-t'], art.get('data-m', '')
    art = clean(art, key)
    text = md(str(art), heading_style='ATX', bullets='-', strip=['a'] if False else None)
    text = re.sub(r'@@MD(\d+)@@', lambda m: MDS[int(m.group(1))], text)
    text = re.sub(r'`([^`\n]+)`([A-Z])', r'- `\1`: \2', text)
    text = re.sub(r'\n{3,}', '\n\n', text).strip()
    text = text.replace('Lesson ' + str(n) + ' ·', '*Chapter ' + str(n) + ' ·', 1)
    text = re.sub(r'^\*Chapter (\d+) · ([^\n]*)', r'*Chapter \1 · \2*', text, flags=re.M)
    qkey = {'why': 'why', 'physiology': 'phys', 'signs': 'signs', 'team': 'team', 'ultrasound': 'us', 'efast': 'efast', 'decisions': 'decide', 'technology': 'tech'}.get(key)
    text += '\n' + (quiz(qkey) if qkey else '')
    nav = []
    if n > 1: nav.append(f'[← Previous](./{n-1:02d}-{arts[n-2]["data-k"]}.md)')
    nav.append('[Index](./README.md)')
    if n < len(arts): nav.append(f'[Next →](./{n+1:02d}-{arts[n]["data-k"]}.md)')
    text += '\n\n---\n\n' + ' · '.join(nav) + '\n'
    fn = f'{n:02d}-{key}.md'
    open(os.path.join(OUT, fn), 'w').write(text)
    index.append(f'| {n} | [{title}](./{fn}) | {mins + " min" if mins.isdigit() else "reference"} |')
# glossary as its own file
g = sorted(data['G'], key=lambda x: x[0].lower())
open(os.path.join(OUT, 'glossary.md'), 'w').write('# Glossary\n\n' + table(['Term', 'Meaning'], g) + '\n[Index](./README.md)\n')
index += ['', '- [Glossary](./glossary.md) (' + str(len(g)) + ' terms)', '- [References](../notes/references.md)', '- [Handbook (deeper reference, 14 chapters)](../handbook/README.md)', '']
open(os.path.join(OUT, 'README.md'), 'w').write('\n'.join(index))
print('wrote', len(arts), 'chapters + glossary')
