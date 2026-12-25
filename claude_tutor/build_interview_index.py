"""Rebuild claude_tutor/INDEX_<folder>.md. usage: python3 claude_tutor/build_interview_index.py"""
import glob, os, re
T = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(T)

def num(path):
    return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', os.path.basename(path))]

for folder in ('interviews', 'Interview_DA'):
    out = [f'# {folder}: books and parts', '', 'Paths are relative to the repository root. '
           'Questions inside each part are ordered most important first.']
    books = sorted((d for d in glob.glob(f'{ROOT}/{folder}/Book*/')), key=lambda d: num(d.rstrip('/')))
    for b, d in enumerate(books, 1):
        out += ['', f'## {b}. {os.path.basename(d.rstrip("/"))}']
        for i, f in enumerate(sorted((x for x in glob.glob(d + '*.md') if not re.search(r'review_|_Outline', x)), key=num), 1):
            text = open(f, encoding='utf-8').read()
            title = next((l[2:].strip() for l in text.splitlines() if l.startswith('# ')), os.path.basename(f))
            title = re.sub(r'[^\w\s&/,():.+-]', '', title).strip()
            n = len(re.findall(r'^#{2,4} Q\d+', text, re.M))
            count = f' ({n} questions)' if n else ''
            out.append(f'{i}. {title}{count} — `{os.path.relpath(f, ROOT)}`')
    open(f'{T}/INDEX_{folder}.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(folder, len(books), 'books')
