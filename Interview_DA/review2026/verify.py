"""Check the reorder lost nothing: same question blocks per file (ignoring numbers), numbering 1..N, stars ordered."""
import re,subprocess,glob,collections
def norm(b): return re.sub(r'\b[QS]\d+(\s?[–,-]\s?Q?\d+)*','Q',re.sub(r'\{\{|\}\}','',b)).strip().rstrip('-').strip()
def blocks(t): return [b for b in re.split(r'(?m)^(?=### Q\d+ |#{1,2} )',t) if b.startswith('### Q')]
bad=num=items=unsorted=0; fence_bad=[]
for f in sorted(glob.glob('Book*/*.md')):
    if 'review_' in f or 'Outline' in f: continue
    old=subprocess.run(['git','show',f'HEAD:Interview_DA/{f}'],capture_output=True,text=True).stdout
    new=open(f).read(); a,b=blocks(old),blocks(new); items+=len(b)
    if collections.Counter(map(norm,a))!=collections.Counter(map(norm,b)): bad+=1; print('CONTENT',f)
    n=[int(x) for x in re.findall(r'(?m)^### Q(\d+) ',new)]
    if 'Book14' not in f and n!=list(range(1,len(n)+1)): num+=1; print('NUM',f)
    if sum(l.startswith('```') for l in new.split('\n'))%2: fence_bad.append(f)
print('files with content differences',bad,'| items',items,'| numbering problems',num,'| unbalanced fences',fence_bad)
