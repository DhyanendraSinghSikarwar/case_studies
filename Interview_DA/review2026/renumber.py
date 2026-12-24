"""Reorder questions (stars, then priority file) inside each file or `##` section,
renumber, remap {{wrapped}} cross-references and strip the braces, rebuild question_index.md.
usage: python review2026/renumber.py [--write]   (run once: a second run would remap again)"""
import re, sys, glob, os, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HEAD = re.compile(r'### Q(\d+) ')
REF = re.compile(r'\{\{\s*(?:Book\s*(\d+),?\s*)?(?:Part\s*(\d+),?\s*)?(?:FAQs?\s*)?Q(\d+)'
                 r'(?:\s?[–-]\s?Q?(\d+))?\s*\}\}')


class File:
    def __init__(self, path):
        self.path = path
        name = os.path.basename(path)[:-3]
        self.name = name
        b = re.match(r'Book(\d+)|Ch\d+', name)
        self.book = int(b.group(1)) if b.group(1) else 14
        p = re.search(r'Part(\d+)', name)
        self.part = int(p.group(1)) if p else None
        self.fixed = self.book == 14 or 'Guide' in name
        # segments: ('text', [lines]) or ('item', {n, lines})
        self.segs = [('text', [])]
        fence = False
        for line in open(path, encoding='utf-8').read().split('\n'):
            m = None if fence else HEAD.match(line)
            if m:
                self.segs.append(('item', {'n': int(m.group(1)), 'lines': [line]}))
            elif not fence and self.segs[-1][0] == 'item' and re.match(r'#{1,2} ', line):
                self.segs.append(('text', [line]))
            elif self.segs[-1][0] == 'item':
                self.segs[-1][1]['lines'].append(line)
            else:
                self.segs[-1][1].append(line)
            if line.lstrip().startswith('```'):
                fence = not fence
        self.items = [s for k, s in self.segs if k == 'item']

    def priority(self):
        f = f'{ROOT}/review2026/priority/{self.name}.txt'
        if not os.path.exists(f):
            return None, []
        rows = [x.strip() for x in open(f) if x.strip()]
        if 'KEEP-ORDER' in rows:
            return 'keep', []
        return 'rank', [[int(n) for n in re.findall(r'Q(\d+)', r)] for r in rows]


def reorder(items, rows):
    rank, group = {}, {}
    for i, row in enumerate(rows):
        for n in row:
            rank[n] = i
            group[n] = i
    blocks = collections.defaultdict(list)
    for it in items:
        blocks[group.get(it['n'], f"solo{it['n']}")].append(it)

    def key(block):
        return (-max(i['lines'][0].count('⭐') for i in block),
                min(rank.get(i['n'], 10**6) for i in block), min(i['n'] for i in block))
    return [it for block in sorted(blocks.values(), key=key) for it in block]


def layout(f):
    """Return the segment list in its new order."""
    mode, rows = f.priority()
    if f.fixed or mode == 'keep':
        return f.segs
    out, run = [], []

    def flush():
        # each run of consecutive items (one section) is reordered on its own
        tails = [re.search(r'(\n\s*(---\s*)?)*$', '\n'.join(it['lines'])).group(0) for it in run]
        new = reorder(run, rows)
        for it, tail in zip(new, tails):  # the separator stays with the position
            body = '\n'.join(it['lines'])
            body = body[:len(body) - len(re.search(r'(\n\s*(---\s*)?)*$', body).group(0))]
            out.append(('item', {'n': it['n'], 'lines': (body + tail).split('\n')}))
        run.clear()
    for kind, seg in f.segs:
        if kind == 'item':
            run.append(seg)
        else:
            if run:
                flush()
            out.append((kind, seg))
    if run:
        flush()
    return out


def main():
    write = '--write' in sys.argv
    files = [File(p) for p in sorted(glob.glob(f'{ROOT}/Book*/*.md'))
             if not os.path.basename(p).startswith('review_') and 'Outline' not in p]
    maps, plans = {}, {}
    for f in files:
        plans[f.name] = layout(f)
        count = 0
        m = maps.setdefault((f.book, f.part), {})
        for kind, seg in plans[f.name]:
            if kind == 'item':
                count += 1
                m[seg['n']] = count
    log = []

    def remap(text, f):
        def one(mm):
            book = int(mm[1]) if mm[1] else f.book
            part = int(mm[2]) if mm[2] else (f.part if book == f.book else None)
            key = (book, part)
            if key not in maps or not maps[key]:
                key = (book, None)  # FAQ files
            table = maps.get(key, {})
            nums = list(range(int(mm[3]), int(mm[4] or mm[3]) + 1))
            if not all(n in table for n in nums):
                log.append(f'dangling {f.name}: {mm[0]}')
                return mm[0]
            new = sorted(table[n] for n in nums)
            if len(new) == 1:
                q = f'Q{new[0]}'
            elif len(new) > 2 and new == list(range(new[0], new[-1] + 1)):
                q = f'Q{new[0]}–Q{new[-1]}'
            else:
                q = ', '.join(f'Q{n}' for n in new)
            pre = (f'Book {book} ' if mm[1] else '') + (f'Part {mm[2]} ' if mm[2] else '')
            return pre + q
        return REF.sub(one, text)

    index = collections.defaultdict(list)
    moved = 0
    for f in files:
        table = maps[(f.book, f.part)]
        moved += sum(o != n for o, n in table.items())
        out = []
        total = len(table)
        for kind, seg in plans[f.name]:
            if kind == 'item':
                new = table[seg['n']]
                lines = list(seg['lines'])
                lines[0] = f'### Q{new} ' + lines[0][HEAD.match(lines[0]).end():]
                out += remap('\n'.join(lines), f).split('\n')
                title = re.sub(r'[⭐🟢🟡🔴]', '', lines[0].split(' ', 2)[2])
                title = remap(title, f).strip().replace('|', '/')
                part = f.part or 7
                index[f.book].append((part, new, f'| B{f.book}Q{new} | {f.book} | {part} | {title} |'
                                      if f.part is None else
                                      f'| B{f.book}P{part}Q{new} | {f.book} | {part} | {title} |'))
            else:
                text = remap('\n'.join(seg), f)
                if total:
                    text = re.sub(r'(\*\*Actual:\*\*\s*|^- Actual:\s*)\d+', rf'\g<1>{total}', text,
                                  count=1, flags=re.M)
                out += text.split('\n')
        if write:
            open(f.path, 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n')
    if write:
        old = open(f'{ROOT}/question_index.md', encoding='utf-8').read().split('\n')
        heads = {int(m[1]): x for x in old if (m := re.match(r'## Book (\d+) ', x))}
        ids = [x.split('|')[1].strip() for x in old if x.startswith('| B')]
        pad = any(re.match(r'B\d+P0\d', i) for i in ids)
        top = []
        for x in old:
            if x.startswith('## Book '):
                break
            top.append(x)
        body = []
        for b in sorted(heads):
            body += [heads[b], '| Q-ID | Book | Part | Canonical question |', '|---|---|---|---|']
            body += [r for _, _, r in sorted(index[b])] + ['']
        open(f'{ROOT}/question_index.md', 'w', encoding='utf-8').write('\n'.join(top + body))
        with open(f'{ROOT}/review2026/renumber_map.tsv', 'w') as fh:
            for (b, p), m in sorted(maps.items(), key=lambda kv: (kv[0][0], kv[0][1] or 0)):
                for o, n in sorted(m.items()):
                    if o != n:
                        fh.write(f'B{b}P{p or "FAQ"}\tQ{o}\tQ{n}\n')
    left = sum(len(REF.findall(open(f.path, encoding="utf-8").read())) for f in files) if write else None
    print('files:', len(files), 'moved:', moved, 'dangling:', len(log), 'wrapped refs left:', left)
    if log:
        print('\n'.join(log[:40]))


main()
