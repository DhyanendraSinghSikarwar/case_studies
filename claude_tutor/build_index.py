"""Rebuild claude_tutor/INDEX.md from the cards. usage: python3 claude_tutor/build_index.py"""
import glob, os
T = os.path.dirname(os.path.abspath(__file__))
FOLDERS = [('case_studies/fintech', 'Fintech'), ('case_studies/ecommerce', 'Ecommerce and quick commerce'),
           ('stats_case_study', 'Statistics'), ('ml_metrics_casestudy', 'ML metrics'),
           ('ml_industry_case_studies/finance', 'Industry: finance'),
           ('ml_industry_case_studies/qcommerce', 'Industry: quick commerce'),
           ('ml_industry_case_studies/edtech', 'Industry: edtech')]
RAW = 'https://raw.githubusercontent.com/DhyanendraSinghSikarwar/case_studies/main/claude_tutor'

def title(path):
    for line in open(path, encoding='utf-8'):
        if line.startswith('# '):
            return line[2:].strip()
    return os.path.basename(path)[:-3]

out = ['# Case study index', '',
       'Card paths below are relative to claude_tutor/. "case_studies" alone means Fintech or Ecommerce: ask which.',
       'Tutor rules: ask which folder; list its cases by number; when one is picked, fetch its card, give the 30-second '
       'summary, then explain end to end one part at a time in simple English, pausing for doubts. Never change files.',
       f'A card link is `{RAW}/<card path>`.', '', '## Folders']
body = []
for folder, name in FOLDERS:
    cards = sorted(f for f in glob.glob(f'{T}/{folder}/*.md') if not f.endswith('_list.md'))
    out.append(f'- {name} (`{folder}`): {len(cards)} cases')
    body += ['', f'## {name} (`{folder}`)']
    body += [f'{i}. {title(f)} — `{os.path.relpath(f, T)}`' for i, f in enumerate(cards, 1)]
open(f'{T}/INDEX.md', 'w', encoding='utf-8').write('\n'.join(out + body) + '\n')
print('\n'.join(out[5:]))
