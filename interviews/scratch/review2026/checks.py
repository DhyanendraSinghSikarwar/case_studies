"""Corpus checks: structure, order, and re-running every ```python block.
usage: python checks.py [glob ...] [--run]"""
import re, sys, glob, subprocess, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor

ITEM = re.compile(r'(?m)^(?=### [QSPCR]\d+ )')

def items(text):
    for b in ITEM.split(text):
        m = re.match(r'### ([QSPCR])(\d+) ', b)
        if m:
            yield m.group(1), int(m.group(2)), b

def structure(path):
    t = open(path, encoding='utf-8').read()
    its = list(items(t))
    out = []
    nums = [n for _, n, _ in its]
    if nums != list(range(1, len(nums) + 1)):
        out.append('numbering not 1..N')
    stars = [b.split('\n')[0].count('⭐') for _, _, b in its]
    if any(stars) and stars != sorted(stars, reverse=True):
        out.append('stars not sorted')
    for k, n, b in its:
        if sum(l.startswith('```') for l in b.split('\n')) % 2:
            out.append(f'{k}{n}: unbalanced fence')
        if 'ANSWER_PENDING' in b:
            out.append(f'{k}{n}: pending')
    return out

def run_block(code, timeout):
    d = tempfile.mkdtemp()
    try:
        open(d + '/x.py', 'w').write(code)
        r = subprocess.run([sys.executable, '-I', 'x.py'], cwd=d, capture_output=True,
                           text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return None if r.returncode == 0 else (r.stderr.strip().splitlines() or ['rc'])[-1][:150]
    except subprocess.TimeoutExpired:
        return 'TIMEOUT'
    finally:
        shutil.rmtree(d, ignore_errors=True)

def run_item(job):
    path, label, blocks, timeout = job
    fails = []
    for i, c in enumerate(blocks):
        err = run_block(c, timeout)
        if err and i:
            err = run_block('\n'.join(blocks[:i + 1]), timeout)
        if err:
            fails.append((path, label, i, err))
    return len(blocks), fails

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    files = sorted(f for a in (args or ['Book*/*.md']) for f in glob.glob(a))
    for f in files:
        for p in structure(f):
            print('STRUCT', f, p)
    if '--run' in sys.argv:
        jobs = []
        for f in files:
            for k, n, b in items(open(f, encoding='utf-8').read()):
                blocks = re.findall(r'(?m)^```python[^\n]*\n(.*?)^```', b, re.S)
                if blocks:
                    jobs.append((f, f'{k}{n}', blocks, 90))
        total, fails = 0, []
        with ThreadPoolExecutor(4) as ex:
            for n, fl in ex.map(run_item, jobs):
                total += n
                fails += fl
        for x in fails:
            print('RUN', *x, sep=' | ')
        print(f'python blocks: {total}  failed: {len(fails)}')
    print('files checked:', len(files))
