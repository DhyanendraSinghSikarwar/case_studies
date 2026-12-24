"""Reorder items (stars, then priority file), renumber, remap cross-references,
rebuild question_index.md.  usage: python renumber.py [--write]
Books 7 and 8 are profile guides: not reordered (their references are still remapped)."""
import re, sys, glob, os, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HEAD = re.compile(r'### ([QSPCR])(\d+) ')
TOKEN = re.compile(r'\bB(?P<bb>\d)P(?P<bp>\d\d)-(?P<bk>[QS])(?P<bn>\d+)\b'
                   r'|\bBook\s*(?P<book>\d)\b'
                   r'|\bParts?\s+(?P<part>\d{1,2})\b'
                   r'|(?P<this>\b(?:[Tt]his part|questions here)\b)'
                   r'|(?P<stop>[.!?]["\')\]]?\s+(?=[A-Z*]))'
                   r'|\b(?P<k>[QS])(?P<a>\d{1,3})\b(?:(?P<dash>\s?[–-]\s?)[QS]?(?P<b>\d{1,3})\b)?')


class Part:
    def __init__(self, path):
        self.path = path
        name = os.path.basename(path)[:-3]
        self.name = name
        self.book = int(re.match(r'Book(\d)', name).group(1))
        self.part = int(re.search(r'Part(\d+)', name).group(1))
        self.pre, self.items, self.post = [], [], []
        fence = False
        cur = None
        for line in open(path, encoding='utf-8').read().split('\n'):
            is_fence = line.lstrip().startswith('```')
            m = None if fence else HEAD.match(line)
            if m:
                cur = {'k': m.group(1), 'n': int(m.group(2)), 'lines': [line]}
                self.items.append(cur)
            elif cur and not fence and self.book in (7, 8) and re.match(r'#{1,3} ', line):
                cur = None
                self.post.append(line)
            elif cur:
                cur['lines'].append(line)
            elif self.items:
                self.post.append(line)
            else:
                self.pre.append(line)
            if is_fence:
                fence = not fence

    def priority(self):
        f = f'{ROOT}/scratch/review2026/priority/{self.name}.txt'
        if not os.path.exists(f):
            return {}
        ids = [x.strip() for x in open(f) if x.strip()]
        return {x: i for i, x in enumerate(ids)}


def order(p):
    if p.book in (7, 8):
        return list(p.items)
    rank = p.priority()
    out = list(p.items)
    for kind in ('Q', 'S'):
        idx = [i for i, it in enumerate(p.items) if it['k'] == kind]
        group = sorted((p.items[i] for i in idx),
                       key=lambda it: (-it['lines'][0].count('⭐'),
                                       rank.get(f"{kind}{it['n']}", 10000), it['n']))
        for i, it in zip(idx, group):
            out[i] = it
    return out


def fmt(k, nums):
    nums = sorted(nums)
    if len(nums) > 2 and nums == list(range(nums[0], nums[-1] + 1)):
        return f'{k}{nums[0]}–{k}{nums[-1]}'
    return ', '.join(f'{k}{n}' for n in nums)


class Mapper:
    def __init__(self, maps):
        self.maps = maps
        self.log = []

    def one(self, key, n, where):
        m = self.maps.get(key)
        if m is None or n not in m:
            self.log.append(f'dangling {where}: B{key[0]}P{key[1]} {key[2]}{n}')
            return n
        return m[n]

    def line(self, text, book, part, where, start=0):
        here = (book, part)
        cur_b, cur_p = book, None
        out, last = [], 0
        mpos, mdepth = 0, 0
        depth = lambda i: text.count('(', 0, i) - text.count(')', 0, i)
        for m in TOKEN.finditer(text, start):
            if m['book'] or m['part']:
                if not (m['part'] and cur_b != book and depth(mpos) == depth(m.start())):
                    mpos, mdepth = m.start(), depth(m.start())
            if m['bb']:
                key = (int(m['bb']), int(m['bp']), m['bk'])
                new = f"B{key[0]}P{key[1]:02d}-{key[2]}{self.one(key, int(m['bn']), where)}"
            elif m['book']:
                cur_b, cur_p = int(m['book']), None
                continue
            elif m['part']:
                cur_p = int(m['part'])
                continue
            elif m['this']:
                cur_b, cur_p, mdepth = book, part, 0
                continue
            elif m['stop']:
                cur_b, cur_p = book, None
                continue
            else:
                before, after = text[:m.start()], text[m.end():]
                k, a = m['k'], int(m['a'])
                if k == 'S' and (re.search(r'\[[^\]]*$', before) or
                                 (cur_b, cur_p if cur_p is not None else part) != (9, 4)):
                    continue
                if before.count('`') % 2 or re.match(r'\s+of\s+\d', after):
                    continue
                if mdepth > 0 and any(depth(i + 1) < mdepth for i in range(mpos, m.start()) if text[i] == ')'):
                    cur_b, cur_p, mdepth = book, None, 0
                b_, p_ = cur_b, cur_p if cur_p is not None else (part if cur_b == book else None)
                post = re.match(r'\)?\s+(?:of|in|from)\s+(?:Book\s*(\d)\s+)?Part\s+(\d+)', after)
                if post:
                    b_, p_ = int(post[1] or book), int(post[2])
                elif not re.search(r'Parts?\s+\d+,?\s*$', before) and \
                        re.match(r'\s+(above|below|here|in this part|of this part)\b', after) or \
                        re.search(r"this part(?:'s)?:?\s*$", before):
                    b_, p_ = here
                elif cur_p is None and cur_b == book and (
                        re.search(r'FY\s?\d*\s*$', before) or
                        re.match(r"(?:[ '\-]*(?:FY)?20\d\d)|\s+(revenue|sales|results|earnings|"
                                 r"target|forecast|budget|planning|roadmap|quarter)", after)):
                    self.log.append(f'skipped-data {where}: {m[0]} | {text[:90]}')
                    continue
                if p_ is None:
                    self.log.append(f'ambiguous {where}: {m[0]} | {text[:90]}')
                    continue
                key = (b_, p_, k)
                if (b_, p_) != here and not post and not re.search(r'Parts?\s+\d+,?\s*$', before):
                    self.log.append(f'carried {where}: {m[0]} -> B{b_}P{p_} | {text[max(0, m.start() - 110):m.end() + 20]}')
                if m['b'] and int(m['b']) > a:
                    new = fmt(k, [self.one(key, n, where) for n in range(a, int(m['b']) + 1)])
                elif m['b']:
                    new = f"{k}{self.one(key, a, where)}{m['dash']}{self.one(key, int(m['b']), where)}"
                else:
                    new = f'{k}{self.one(key, a, where)}'
            out.append(text[last:m.start()] + new)
            last = m.end()
        out.append(text[last:])
        return ''.join(out)

    def block(self, lines, p, item=None):
        fence = False
        res = []
        for i, line in enumerate(lines):
            where = f"{p.name}:{item['k']}{item['n']}" if item else p.name
            if line.lstrip().startswith('```'):
                fence = not fence
                res.append(line)
            elif fence:
                if re.match(r'\s*(#|--)', line) or re.match(r'\s*"""Q\d', line):
                    line = self.line(line, p.book, p.part, where)
                else:  # code: trailing comment in full; elsewhere only explicit "Part N Qm"
                    cut = re.search(r'\s{2,}(#|--)\s', line)
                    head, tail = (line[:cut.start()], line[cut.start():]) if cut else (line, '')
                    head = re.sub(r'(?:\bBook\s*\d\s+)?\bPart\s+\d{1,2}\s+Q\d{1,3}\b',
                                  lambda m: self.line(m[0], p.book, p.part, where), head)
                    line = head + (self.line(tail, p.book, p.part, where) if tail else '')
                res.append(line)
            else:
                h = HEAD.match(line) if item and i == 0 else None
                res.append(self.line(line, p.book, p.part, where, h.end() if h else 0))
        return res


def main():
    write = '--write' in sys.argv
    parts = [Part(f) for f in sorted(glob.glob(f'{ROOT}/Book*/*.md'))]
    maps, orders = {}, {}
    for p in parts:
        orders[p.name] = order(p)
        count = collections.Counter()
        for it in orders[p.name]:
            count[it['k']] += 1
            new = count[it['k']] if p.book not in (7, 8) else it['n']
            maps.setdefault((p.book, p.part, it['k']), {})[it['n']] = new
    mp = Mapper(maps)
    moved = sum(o != n for m in maps.values() for o, n in m.items())
    index = collections.defaultdict(list)
    for p in parts:
        if p.book in (7, 8):  # profile guides: remap references only, keep layout
            src = open(p.path, encoding='utf-8').read()
            text = '\n'.join(mp.block(src.split('\n'), p))
            if write and text != src:
                open(p.path, 'w', encoding='utf-8').write(text)
            continue
        pre = mp.block(p.pre, p)
        stars = collections.Counter(it['lines'][0].count('⭐') for it in p.items)
        total = len(p.items)
        if p.book not in (7, 8):
            tail = f'**Actual:** {total} (⭐⭐⭐ {stars[3]}, ⭐⭐ {stars[2]}, ⭐ {stars[1]})'
            pre = [re.sub(r'\*\*Actual:\*\*\s*\d+(\s*\([^)]*\))?', tail, x) for x in pre]
            pre = [re.sub(r'\s*Stars:\s*\d+ x ⭐.*$', '', x) for x in pre]
        sep = any(l.strip() == '---' for it in p.items for l in it['lines'][-6:])
        blocks = []
        for it in orders[p.name]:
            lines = mp.block(it['lines'], p, it)
            new = maps[(p.book, p.part, it['k'])][it['n']]
            lines[0] = f"### {it['k']}{new} " + lines[0][HEAD.match(lines[0]).end():]
            while lines and lines[-1].strip() in ('', '---'):
                lines.pop()
            blocks.append('\n'.join(lines))
            if it['k'] in 'QSP' and p.book not in (7, 8):
                title = re.sub(r'[⭐🟢🟡🔴]', '', lines[0].split(' ', 2)[2]).strip().replace('|', '/')
                index[p.book].append(f"| B{p.book}P{p.part:02d}-{it['k']}{new} | {p.part} | {title} |")
        post = mp.block(p.post, p)
        body = ('\n\n---\n\n' if sep else '\n\n').join(blocks)
        text = '\n'.join(pre).rstrip('\n') + '\n\n' + body + '\n'
        if any(x.strip() for x in post):
            text += '\n' + '\n'.join(post).strip('\n') + '\n'
        if write:
            open(p.path, 'w', encoding='utf-8').write(text)
    if write:
        titles = {1: 'DS / ML Technical', 2: 'GenAI / LLM / RAG / Agentic AI', 3: 'SQL and pandas',
                  4: 'MLOps and Cloud', 5: 'DSA in Python', 6: 'Scenarios', 9: 'Soft Skills'}
        out = ['# question_index.md',
               'Canonical questions per book. Check before adding a question (avoid cross-part duplicates).', '']
        for b, t in titles.items():
            out += [f'## Book {b} — {t}', '| Q-ID | Part | Canonical question |', '|---|---|---|'] + index[b] + ['']
        open(f'{ROOT}/question_index.md', 'w', encoding='utf-8').write('\n'.join(out))
        with open(f'{ROOT}/scratch/review2026/renumber_map.tsv', 'w') as f:
            for (b, pt, k), m in sorted(maps.items()):
                for o, n in sorted(m.items()):
                    if o != n:
                        f.write(f'B{b}P{pt:02d}\t{k}{o}\t{k}{n}\n')
    kinds = collections.Counter(x.split()[0] for x in mp.log)
    print('moved items:', moved, dict(kinds))
    open(f'{ROOT}/scratch/review2026/renumber_log.txt', 'w').write('\n'.join(mp.log) + '\n')


main()
