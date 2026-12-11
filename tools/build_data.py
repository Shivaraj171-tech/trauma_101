"""Write the project's structured data files (CSV/JSON/BibTeX) into data/.

Sources for every number are recorded in the files themselves. Values come from abstracts and
summaries; verify against full texts before formal citation.
Run from the repository root:  python3 tools/build_data.py
"""
import csv, json, os, re, html as H
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'data')
cd = json.load(open(os.path.join(D, 'course_data.json')))
page = BeautifulSoup(open(os.path.join(ROOT, 'docs', 'index.html')).read(), 'html.parser')

def w(name, header, rows):
    with open(os.path.join(D, name), 'w', newline='') as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)
    return name, len(rows)
made = []

# 1. Shock classes
made.append(w('shock_classes_atls.csv', ['class', 'blood_loss_percent', 'blood_loss_ml_70kg', 'heart_rate', 'blood_pressure', 'pulse_pressure', 'respiratory_rate', 'urine_output', 'mental_state', 'base_deficit_meq_l', 'blood_products', 'source'],
    [[c['c'], p, c['ml'], c['hr'], c['bp'], c['pp'], c['rr'], c['uo'], c['cns'], c['bd'], c['bl'], 'ATLS-derived tables (WikEM; PMC10241213); check ATLS 11 manual']
     for c, p in zip(cd['cls'], ['<15', '15-30', '30-40', '>40'])]))

# 2. eFAST windows (with positions on the project's body illustration, figure units)
fig_xy = {1: (180, 316), 2: (95, 355), 3: (265, 348), 4: (180, 461), 5: (120, 229), 6: (240, 229)}
made.append(w('efast_windows.csv', ['window', 'name', 'looking_for', 'probe_placement', 'normal_appearance', 'positive_appearance', 'pitfalls', 'clinical_action', 'illustration_x', 'illustration_y'],
    [[x['n'], x['t'], x['q'], x['probe'], x['norm'], x['pos'], x['pit'], x['act'], *fig_xy[x['n']]] for x in cd['wins']]))

# 3. eFAST diagnostic performance
made.append(w('efast_performance.csv', ['measure', 'population', 'value', 'source', 'url'], [
    ['sensitivity', 'ED series (single estimate)', '75.8%', 'Review of FAST performance in the ED', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5536884'],
    ['sensitivity', 'multiple studies (range)', '85-96%', 'StatPearls NBK470479', 'https://www.ncbi.nlm.nih.gov/books/NBK470479/'],
    ['sensitivity', 'penetrating trauma (range)', '28-100%', 'StatPearls NBK470479 / ACEP Sonoguide', 'https://www.acep.org/sonoguide/basic/fast'],
    ['sensitivity', 'peritoneal free fluid', '42%', 'WikEM EFAST exam', 'https://wikem.org/wiki/EFAST_exam'],
    ['sensitivity', 'need for laparotomy, penetrating', 'about 50%', 'StatPearls NBK470479', 'https://www.ncbi.nlm.nih.gov/books/NBK470479/'],
    ['sensitivity', 'hypotensive patients', 'approaching 100%', 'StatPearls NBK470479', 'https://www.ncbi.nlm.nih.gov/books/NBK470479/'],
    ['sensitivity', 'general', '73-96%', 'Madtown Sono (University of Wisconsin)', 'https://madtownsono.emed.wisc.edu/efast-2/'],
    ['specificity', 'general', '94-98%', 'Madtown Sono; WikEM', 'https://madtownsono.emed.wisc.edu/efast-2/'],
    ['detection threshold', 'in-vivo instillation study (2026)', 'reliable only beyond ~1000 mL; hepatorenal recess most sensitive', 'PubMed 42658233', 'https://pubmed.ncbi.nlm.nih.gov/42658233/'],
    ['sensitivity', 'pregnant patients', '61% (specificity 94.4%)', 'Radiology 2004;233(2)', 'https://pubs.rsna.org/doi/full/10.1148/radiol.2332031671'],
    ['sensitivity', 'pregnant patients (summary)', 'about 11% for free fluid', 'AAST trauma in pregnancy', 'https://www.aast.org/'],
    ['pattern', 'children', 'positive scans most often in the pelvic view', 'Yale pediatric FAST teaching', 'https://medicine.yale.edu/media-player/fast-final-1/']]))

# 4. Mimics table from the course
rows = []
t = page.select_one('table.mim')
for tr in t.select('tbody tr'):
    rows.append([td.get_text(' ', strip=True) for td in tr.find_all('td')])
made.append(w('efast_mimics.csv', ['finding', 'who', 'what_it_is', 'how_handled'], rows))

# 5. Disposition rules
lab = {'s': 'stable', 'u': 'unstable', 'n': 'negative', 'p': 'positive abdomen', 't': 'positive thorax', 'c': 'pericardial fluid'}
made.append(w('efast_disposition_rules.csv', ['hemodynamics', 'efast_result', 'next_step', 'reasoning', 'source'],
    [[lab[k[0]], lab[k[1]], v[0], v[1], 'Adapted from WikEM EFAST and ACEP guidance; local protocols take precedence'] for k, v in cd['dmap'].items()]))

# 6. Scores and thresholds (JSON)
scores = {
 'abc_score': {'name': 'Assessment of Blood Consumption (ABC) score', 'items': ['Penetrating mechanism', 'SBP <= 90 mmHg in ED', 'HR >= 120 /min in ED', 'Positive FAST'],
               'points_each': 1, 'threshold_consider_mtp': 2, 'massive_transfusion_definition': '>= 10 units red cells in 24 h (most common definition)',
               'source': 'https://www.mdcalc.com/calc/1228/abc-score-massive-transfusion'},
 'shock_index': {'formula': 'HR / SBP', 'normal_adult': '0.5-0.7', 'warning': 'about 1 or above (one published MT screen uses SI >= 1)'},
 'compensatory_reserve_zones': {'green': '>= 60%', 'yellow': '30-59%', 'red': '< 30%',
               'source': 'Convertino VA et al. J Trauma Acute Care Surg 2020;89:S169-S174 (n = 285)'},
 'tranexamic_acid_crash2': {'dose': '1 g over 10 min, then 1 g over 8 h',
               'death_due_to_bleeding_rr': {'<= 3 h': [0.72, 0.63, 0.83], '> 3 h': [1.44, 1.21, 1.84]},
               'trial': 'n = 20,211; 274 hospitals; 40 countries', 'source': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5282847'},
 'physiology_reference_values': {'blood_volume': 'about 7% of body weight (~5 L at 70 kg)', 'capillary_refill_normal': '< ~2 s',
               'urine_output_target_adult': '~0.5 mL/kg/h', 'lactate_abnormal': '> ~2 mmol/L', 'speed_of_sound_soft_tissue_m_s': 1540,
               'note': 'Standard teaching values; confirm with local protocols'}}
json.dump(scores, open(os.path.join(D, 'scores_and_thresholds.json'), 'w'), indent=1, ensure_ascii=False); made.append(('scores_and_thresholds.json', len(scores)))

# 7. Epidemiology
made.append(w('epidemiology.csv', ['measure', 'value', 'population', 'source', 'url'], [
    ['share of trauma deaths due to hemorrhage', '30-40%', 'mixed (review)', 'Kauvar, Lefering & Wade, J Trauma 2006', 'https://apps.dtic.mil/sti/pdfs/ADA628017.pdf'],
    ['share of hemorrhage deaths before hospital', '33-56%', 'mixed (review)', 'Kauvar, Lefering & Wade, J Trauma 2006', 'https://apps.dtic.mil/sti/pdfs/ADA628017.pdf'],
    ['in-hospital trauma deaths judged preventable', '58%', '2,057 eligible deaths, 5 Indian urban hospitals', 'Roy et al., BMC Health Serv Res 2017;17:142', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5314603/'],
    ['preventable, mild ISS', '71%', 'same', 'Roy et al. 2017', ''], ['preventable, moderate ISS', '56%', 'same', 'Roy et al. 2017', ''],
    ['preventable, severe ISS', '60%', 'same', 'Roy et al. 2017', ''], ['preventable, profound ISS', '44%', 'same', 'Roy et al. 2017', ''],
    ['acute traumatic coagulopathy on admission', 'up to ~30%', 'injured patients', 'Springer chapter citing Neal et al. 2015', 'https://link.springer.com/10.1007/978-3-319-52429-0_5']]))

# 8. Technology evidence
made.append(w('technology_evidence.csv', ['domain', 'study', 'year', 'design', 'n', 'task', 'result', 'url'], [
    ['physiological reserve', 'Johnson et al., Shock 49(3):295-300', 2018, 'prospective, level I trauma centre', 89, 'predict hemorrhage needing life-saving intervention', 'AUROC CRI 0.83 vs SBP 0.62', 'https://scholars.uthscsa.edu/en/publications/compensatory-reserve-index-performance-of-a-novel-monitoring-tech/'],
    ['physiological reserve', 'Convertino et al., J Trauma Acute Care Surg 89:S169', 2020, 'validation', 285, 'dashboard thresholds for CRM', 'green >=60, yellow 30-59, red <30', 'https://scholars.uthscsa.edu/en/publications/validating-clinical-threshold-values-for-a-dashboard-view-of-the-/'],
    ['physiological reserve', 'Transfusion 61 S1:S167-S173', 2021, 'trauma cohort', 205, 'CRM vs SBP and lactate', 'CRM identified need for LSI earlier', 'https://pubmed.ncbi.nlm.nih.gov/34269439/'],
    ['AI ultrasound', 'Cheng et al., Front Med 8:707437', 2021, 'retrospective, single centre', '', 'free fluid in Morison pouch (ResNet50-V2)', 'accuracy 94.1% validation, 91.4% test', 'https://pubmed.ncbi.nlm.nih.gov/34631730/'],
    ['AI ultrasound', 'Leo et al., J Digit Imaging 36:2035-2050', 2023, 'deep learning', '', 'presence and location of hemoperitoneum on FAST', 'see paper', 'https://www.researchgate.net/publication/371386142'],
    ['AI ultrasound', 'PLOS ONE (landmark localisation)', 2026, 'prospective enrolment', 218, 'localise FAST anatomic landmarks', '2,218 videos, 323,304 frames', 'https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0360536'],
    ['AI ultrasound', 'Bioengineering 13(5):550 (lightweight network)', 2026, 'animal (rabbit liver hemorrhage) dataset', '', 'free-fluid detection', '677 frames', 'https://doi.org/10.3390/bioengineering13050550'],
    ['AI ultrasound', 'BMC Med Imaging scoping review', 2026, 'scoping review', '21 studies', 'AI for trauma ultrasound', 'mostly retrospective, single view', 'https://link.springer.com/article/10.1186/s12880-026-02603-w'],
    ['AI ultrasound', 'Meta-analysis, PubMed 42143253', 2026, 'systematic review and meta-analysis', '', 'AI-assisted PoCUS for free fluid', 'pooled values not yet extracted', 'https://pubmed.ncbi.nlm.nih.gov/42143253/'],
    ['robotic ultrasound', 'Semi-autonomous remote trauma assessment, IEEE BIBE', 2019, 'phantom', '', 'compute FAST probe positions, avoid wounds', 'localisation ~0.94 +/- 0.18 cm', 'https://ieeexplore.ieee.org/document/8941790/'],
    ['robotic ultrasound', 'Autonomous eFAST by learning from demonstrations', '', 'robot manipulator', '', 'autonomous eFAST scanning', 'see paper', 'https://www.researchgate.net/publication/261353145'],
    ['robotic ultrasound', 'Jiang, Salcudean, Navab, Med Image Anal', 2023, 'review', '', 'robotic ultrasound state of the art', '', 'https://arxiv.org/abs/2307.05545v2']]))

# 9. Datasets
made.append(w('datasets.csv', ['name', 'content', 'size', 'access_license', 'relevance', 'url'], [
    ['VitalDB', 'intraoperative vital signs incl. arterial pressure and PPG waveforms, clinical data', '6,388 surgical cases', 'open; CC BY 4.0 (PhysioNet / AWS)', 'develop and pretrain waveform-based reserve and hypotension models (not trauma)', 'https://physionet.org/content/vitaldb/'],
    ['Barcelona SICU signals', 'continuous ICU waveforms (ECG, PPG, invasive arterial pressure)', '63,763 tracks', 'PhysioNet open access', 'external validation of waveform models', 'https://physionet.org/content/barcelona-sicu-signals/'],
    ['FAST landmark dataset (PLOS ONE 2026)', 'FAST videos with organ landmarks', '218 subjects; 2,218 videos', 'check with authors', 'landmark localisation benchmark', 'https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0360536'],
    ['Rabbit liver hemorrhage FAST frames (Bioengineering 2026)', 'ultrasound frames with free fluid', '677 frames', 'check with authors', 'pretraining for free-fluid detection', 'https://doi.org/10.3390/bioengineering13050550'],
    ['The POCUS Atlas', 'teaching clips including positive FAST', 'varies', 'free to view for education; not a training dataset without permission', 'human review and teaching', 'https://www.thepocusatlas.com/trauma-teaching'],
    ['Local prospective collection', 'robot-acquired eFAST clips, waveforms, outcomes', 'to be planned', 'IEC approval, consent, DPDP Act', 'primary development and validation data', '']]))

# 10. Standards and regulation
made.append(w('standards_and_regulation.csv', ['item', 'type', 'relevance', 'status_note', 'url'], [
    ['IEC 60601-1', 'standard', 'general safety of medical electrical equipment', 'parent standard for the 60601 family', 'https://webstore.iec.ch/'],
    ['IEC 60601-2-37:2024', 'standard', 'basic safety and essential performance of ultrasonic diagnostic and monitoring equipment', 'edition 3.0, July 2024; replaces 2007+A1:2015', 'https://webstore.iec.ch/publication/78093'],
    ['IEC 80601-2-77:2019 (+A1:2023)', 'standard', 'robotically assisted surgical equipment; informative for a patient-contacting robot', 'revision under development; scope is surgical', 'https://committee.iso.org/sites/tc299/home/projects/published/iec-80601-2-772019.html'],
    ['ISO 14971', 'standard', 'risk management for medical devices', 'confirm current edition', 'https://www.iso.org/'],
    ['ISO 13485', 'standard', 'quality management system for medical devices', 'confirm current edition', 'https://www.iso.org/'],
    ['IEC 62304', 'standard', 'medical device software life cycle', 'confirm current edition', 'https://webstore.iec.ch/'],
    ['IEC 62366-1', 'standard', 'usability engineering', 'confirm current edition', 'https://webstore.iec.ch/'],
    ['Medical Devices Rules, 2017 (India)', 'regulation', 'risk classes A (low), B (low-moderate), C (moderate-high), D (high)', 'Class C/D manufacture licensed centrally', 'https://cdsco.gov.in/opencms/opencms/en/Medical-Device-Diagnostics/Medical-Device-Diagnostics/'],
    ['CDSCO Guidance on Medical Device Software (CDSCO/MD/GD/MDSW/01/2026)', 'guidance', 'classification and requirements for SaMD/SiMD incl. AI/ML', 'final guidance July 2026; software driving hardware takes the hardware class', 'https://www.cdsco.gov.in/opencms/export/sites/CDSCO_WEB/Pdf-documents/Guidance-document-on-Medical-Device-Software-under-MDR-2017.pdf'],
    ['ICMR National Ethical Guidelines (2017)', 'guideline', 'ethics committee review of research on human participants', 'confirm with institutional ethics committee', 'https://ethics.ncdirindia.org/'],
    ['CTRI registration', 'registry', 'prospective clinical studies in India', 'register before enrolment', 'https://ctri.nic.in/'],
    ['Digital Personal Data Protection Act, 2023', 'law', 'handling of patient data', 'confirm rules in force', 'https://www.meity.gov.in/'],
    ['STARD 2015', 'reporting guideline', 'diagnostic accuracy studies', '', 'https://www.equator-network.org/reporting-guidelines/stard/'],
    ['TRIPOD+AI', 'reporting guideline', 'prediction models using machine learning', '', 'https://www.equator-network.org/']]))

# 11. Timeline and glossary
made.append(w('trauma_call_timeline.csv', ['time', 'phase', 'actions', 'team_leader_reasoning', 'active_roles'],
    [[s['t'], s['h'], ' | '.join(s['a']), s['th'], ' '.join(s['r'])] for s in cd['steps']]))
made.append(w('glossary.csv', ['term', 'definition'], sorted(cd['G'], key=lambda x: x[0].lower())))
made.append(w('quiz_bank.csv', ['chapter_key', 'question', 'options', 'correct_option', 'explanation'],
    [[k, q[0], ' | '.join(q[1]), q[1][q[2]], q[3]] for k, qs in cd['Q'].items() for q in qs]))

# 12. BibTeX from notes/references.md
refs = open(os.path.join(ROOT, 'notes', 'references.md')).read()
bib, n = [], 0
for line in refs.splitlines():
    m = re.match(r'- (.+)', line)
    if not m or '](' not in m.group(1): continue
    n += 1
    links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', m.group(1))
    title = re.sub(r'\s*\[[^\]]+\]\([^)]+\)', '', m.group(1)).strip(' ·.')
    yr = re.search(r'\b(19|20)\d{2}\b', title)
    bib.append(f'@misc{{ref{n:02d},\n  title = {{{title}}},\n  year = {{{yr.group(0) if yr else ""}}},\n  url = {{{links[0][1]}}},\n  note = {{Collected for trauma_101; verify details against the source}}\n}}\n')
open(os.path.join(D, 'references.bib'), 'w').write('\n'.join(bib)); made.append(('references.bib', n))

for name, k in made: print(f'{name}: {k}')
