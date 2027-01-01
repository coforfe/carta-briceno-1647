"""Compare analisis/tabla.tsv with other keys: how many of our read groups have the same value there.
Usage: python3 -I analisis/comparar_claves.py . <folder with key files> > resultados/comparacion_claves.tsv
Any TSV/JSON layout is read both ways (code->value and value->code); the better direction is kept."""
import sys, json, re, unicodedata
from pathlib import Path

def nv(s):
    s = unicodedata.normalize('NFD', str(s).lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('h', '').replace('ç', 'z')
    return re.sub(r'[^a-z0-9ñ]', '', s)

def nc(g):
    return g.strip().rstrip('?').lower()

def pares(path):
    txt = Path(path).read_text(encoding='utf-8', errors='replace')
    out = []
    if path.suffix == '.json':
        try: d = json.loads(txt)
        except Exception: return out
        def walk(x):
            if isinstance(x, dict):
                for k, v in x.items():
                    if isinstance(v, (str, int)): out.append((str(k), str(v)))
                    elif isinstance(v, list) and all(isinstance(i, (str, int)) for i in v):
                        for i in v: out.append((str(k), str(i)))
                    elif isinstance(v, dict) and any(f in v for f in ('value', 'plain', 'meaning')):
                        val = next(v[f] for f in ('value', 'plain', 'meaning') if f in v)
                        if isinstance(val, list):
                            for i in val: out.append((str(k), str(i)))
                        else: out.append((str(k), str(val)))
                    else: walk(v)
            elif isinstance(x, list):
                for i in x: walk(i)
        walk(d); return out
    for l in txt.splitlines():
        if not l.strip() or l.startswith('#'): continue
        c = l.split('\t') if '\t' in l else re.split(r'\s+', l.strip(), maxsplit=2)
        if len(c) < 2: continue
        vals = re.split(r'\s*[/,|]\s*|\s+or\s+', c[1]) if c[1] else ['']
        for v in vals: out.append((c[0], v))
    return out

raiz = Path(sys.argv[1])
nuestra = {}
for l in (raiz / 'analisis' / 'tabla.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    g, v, s = l.split('\t')[:3]
    if s == 'visto' and v not in ('-', '?'): nuestra[nc(g)] = nv(v)
print('key_file\tour_groups_found\tsame_value\tshare_of_our_%d\texamples' % len(nuestra))
filas = []
for f in sorted(Path(sys.argv[2]).iterdir()):
    pp = pares(f); best = (0, 0, [])
    for direc in (0, 1):
        m = {}
        for a, b in pp:
            k, v = (a, b) if direc == 0 else (b, a)
            m.setdefault(nc(k), set()).add(nv(v))
        found = [g for g in nuestra if g in m]
        same = [g for g in found if nuestra[g] in m[g]]
        if (len(same), len(found)) > best[:2]: best = (len(same), len(found), same)
    filas.append((best[0], f.name, best[1], best[2]))
for same, name, found, ex in sorted(filas, reverse=True):
    print(f'{name}\t{found}\t{same}\t{same/len(nuestra):.2f}\t{" ".join(g+"="+nuestra[g] for g in ex[:12])}')
