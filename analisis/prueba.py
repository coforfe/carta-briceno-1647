"""Held-out test of resultados/protocolo.md: the frozen table on the cipher of 84 against the clear text of 83.
Usage: python3 -I analisis/prueba.py .   (writes resultados/prueba.md)"""
import sys, random, difflib, re
from pathlib import Path
raiz = Path(sys.argv[1])
sys.path.insert(0, str(raiz / 'analisis'))
from comun import grupos, claro, norma, norma2, limpio
from descifrar import tabla

def medida(salida, texto, f=None):
    f = f or norma
    a, b = f(salida), f(texto)
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sum(x.size for x in m.get_matching_blocks()) / len(b)

def aplicar(gs, t):
    return ''.join(t.get(limpio(g), '') for g in gs)

T = tabla(raiz / 'analisis' / 'tabla.tsv')
texto83 = claro(raiz / 'transcripcion' / 'claro_83.txt', desde='abisos', hasta='puede saber')
res = {}
for nombre, path in (('copy as committed before the table (f666a83)', raiz / 'transcripcion' / 'cifra_84_antes.txt'),
                     ('copy with the 16 -> ib fix (by shape)', raiz / 'transcripcion' / 'cifra_84.txt')):
    gs = [g for _, g in grupos(path)]
    real = medida(aplicar(gs, T), texto83)
    rnd = random.Random(1647); claves = list(T); vals = [T[k] for k in claves]; baraj = []
    for _ in range(200):
        rnd.shuffle(vals); baraj.append(medida(aplicar(gs, dict(zip(claves, vals))), texto83))
    res[nombre] = (real, max(baraj), sum(baraj) / len(baraj), len(gs), medida(aplicar(gs, T), texto83, norma2))

# positive control: Cyphersolver's briceno1645 copy, key and text of the time
aj = raiz / 'datos' / 'ajenos' / 'briceno1645'
K = {}
for l in (aj / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith(('#', 'sign')):
        c = l.split('\t'); K[c[0]] = c[1] if len(c) > 1 else ''
def val(s):
    v = K.get(s)
    if v is None: v = K.get(re.sub(r"['.?]+$", '', s), '')
    return '' if v in ('-', None) else v
sig = []
for l in (aj / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#'):
        sig += re.sub(r'\[[^\]]*\]', '', l.split(':', 1)[1]).split()
per = ' '.join(re.sub(r'\[claro:[^\]]*\]', '', l.split(':', 1)[1]) for l in (aj / 'period_text.txt').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#'))
pos = medida(''.join(val(s) for s in sig), per)

L = ['# Held-out test: the frozen table on 84 against 83', '',
     f'Letters of the cipher part of 83 (from «abisos» to «puede saber»), normalised: {len(norma(texto83))}.', '',
     '| Copy of 84 | Groups | Measure | Best of 200 shuffled keys | Mean of shuffled keys |', '|:-|:-:|:-:|:-:|:-:|']
for k, (r, b, m, n, r2) in res.items():
    L.append(f'| {k} | {n} | {r:.3f} | {b:.3f} | {m:.3f} |')
L += ['', 'Not in the protocol, reported apart: with b = v and ce, ci = ze, zi also merged (83 writes abisos, caminaba, dezian where the key gives v and c), the measure is ' + ', '.join(f'{v[4]:.3f} ({k})' for k, v in res.items()) + '.']
L += ['', f'Positive control (briceno1645: Cyphersolver copy, key and text of the time, same measure): {pos:.3f}.', '',
      'Rule written before the test: pass at 0.80 or more and above every shuffled key; refuted under 0.60 or not above the best shuffled key; weak in between.']
r0 = res['copy as committed before the table (f666a83)'][0]; r1 = res['copy with the 16 -> ib fix (by shape)'][0]
def juicio(r, b): return 'pass' if r >= 0.80 and r > b else ('refuted' if r < 0.60 or r <= b else 'weak')
L += ['', f'Result on the copy as committed: **{juicio(r0, res["copy as committed before the table (f666a83)"][1])}**; with the fix by shape: **{juicio(r1, res["copy with the 16 -> ib fix (by shape)"][1])}**.']
(raiz / 'resultados' / 'prueba.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
print('\n'.join(L))
