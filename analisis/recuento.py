"""Whole-word count (resultados/protocolo.md): a word of the clear text counts as read when the output of the table
covers all its letters in order, with nothing extra inside it. Both sides normalised as in comun.norma.
Usage: python3 -I analisis/recuento.py . [v2]   (writes resultados/recuento.md, or recuento_v2.md on the copies cifra_*_v2.txt)"""
import sys, re, difflib
from pathlib import Path
raiz = Path(sys.argv[1]); sys.path.insert(0, str(raiz / 'analisis'))
VER = sys.argv[2] if len(sys.argv) > 2 else ''; SUF = '_' + VER if VER else ''
from comun import grupos, claro, norma, norma2, limpio
from descifrar import tabla

def cuenta(salida, texto, f=norma):
    pal = [w for w in (f(x) for x in re.split(r'[\s,.;:]+', texto)) if w]
    b, spans = '', []
    for w in pal:  # a letter shared across a word boundary is written once, as in the joined output
        s = len(b) - 1 if b and b[-1] == w[0] else len(b)
        b += w[1:] if b and b[-1] == w[0] else w
        spans.append((s, len(b)))
    a = f(salida)
    ok = [False] * len(b); rotura = set()
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            for j in range(j1, j2): ok[j] = True
        elif tag == 'insert':
            rotura.add(j1)
    leidas, faltan = 0, []
    for w, (s, e) in zip(pal, spans):
        if all(ok[s:e]) and not any(s < r < e for r in rotura): leidas += 1
        else: faltan.append(w)
    return leidas, len(pal), faltan

T = tabla(raiz / 'analisis' / 'tabla.tsv')
T2 = dict(T)
for l in (raiz / 'analisis' / 'tabla_adiciones.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    g, v = l.split('\t')[:2]; T2[g] = '' if v == '-' else v
piezas = {'84': (f'cifra_84{SUF}.txt', 'claro_83.txt', 'abisos', 'puede saber'), '52': (f'cifra_52{SUF}.txt', 'claro_51.txt', 'venido', 'con esta.')}
def salida(cif, t): return ''.join(t.get(limpio(g), '') for _, g in grupos(raiz / 'transcripcion' / cif))
L = ['# Whole words read' + (f' (copies {VER})' if VER else ''), '', 'A word of the clear copy counts when the table\'s output has all its letters in order and nothing extra inside it.',
     'The clear copies are not word-for-word copies of the cipher (see the notes), so words that the cipher does not carry count as not read.', '',
     '| Figure | Piece | Table | Words read | Words | Share |', '|:-:|:-:|:-|:-:|:-:|:-:|']
res = {}
for fig, pz, t, nom in (('a', '84', T, 'frozen'), ('b', '52', T, 'frozen'), ('c', '84', T2, 'frozen + additions'), ('c', '52', T2, 'frozen + additions')):
    cif, cl, d, h = piezas[pz]
    r, n, f = cuenta(salida(cif, t), claro(raiz / 'transcripcion' / cl, desde=d, hasta=h)); res[(fig, pz)] = (r, n, f)
    L.append(f'| ({fig}) | {pz} | {nom} | {r} | {n} | {100*r/n:.1f} % |')
r = res[('c', '84')][0] + res[('c', '52')][0]; n = res[('c', '84')][1] + res[('c', '52')][1]
L.append(f'| (c) | both | frozen + additions | {r} | {n} | {100*r/n:.1f} % |')
L += ['', 'Not in the protocol, reported apart: the same count with b = v and ce, ci = ze, zi also merged.', '', '| Figure | Piece | Words read | Words | Share |', '|:-:|:-:|:-:|:-:|:-:|']
for fig, pz, t in (('a', '84', T), ('b', '52', T), ('c', '84', T2), ('c', '52', T2)):
    cif, cl, d, h = piezas[pz]
    r2, n2, _ = cuenta(salida(cif, t), claro(raiz / 'transcripcion' / cl, desde=d, hasta=h), norma2)
    L.append(f'| ({fig}) | {pz} | {r2} | {n2} | {100*r2/n2:.1f} % |')
for k in (('c', '84'), ('c', '52')):
    L += ['', f'Words not read in {k[1]} with the additions: ' + ' '.join(res[k][2])]
(raiz / 'resultados' / f'recuento{SUF}.md').write_text('\n'.join(L) + '\n', encoding='utf-8'); print('\n'.join(L))
