"""Write analisis/tabla.tsv: the key as rebuilt from the cipher of 3602,52 against the clear letter 3602,51 ONLY.

Every value below was read by lining up 52 with 51 (analisis/alinear.py helped with the lining up).
Source column: 'visto' = the group occurs in 52 and its value was read there;
'regla' = not in 52, filled by a pattern seen in 52 (vowel + consonant letter pairs);
'serie' = not in 52, filled by a run of numbers seen in 52 (25-29 ca..cu, etc.).
Usage: python3 -I analisis/hacer_tabla.py .
"""
import sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / 'analisis'))
from comun import grupos, limpio

raiz = Path(sys.argv[1])
usos = collections.Counter(limpio(g) for _, g in grupos(raiz / 'transcripcion' / 'cifra_52.txt'))

V = 'aeiou'
# Patterns seen in 52 for a vowel followed by a letter (Vt = dV means 'et' = 'de'), and r + vowel written z + vowel.
PAUTA = {'t': 'd{v}', 'b': 't{v}', 'x': 'n{v}', 'z': 'l{v}', 'p': 'v{v}', 'r': 'f{v}', 'c': 'g{v}', 'd': '{v}n', 'm': '{v}s'}
SERIE = {25: 'c', 30: 'h', 40: 'm', 45: 'p', 50: 's'}

# Values read in 52 (group: value, note). 'para' etc. are whole words of the nomenclator.
LEIDO = {
 'ot': ('do', 'read as no/ño in 4 places where 51 has no (Justiniano twice, y no teniendo, empeño): a slip of the cipherer, or ox and ot look alike in this hand'),
 '1': ('r', 'before z+vowel it marks the strong r at the start of a word: 1 za = ra(fael), 1 zo = ro(ta), 1 zi = (co)rri(ente)'),
 '1?': None,
 '2': ('i', 'im(poner) = 2 10'), '4': ('a', ''), '6': ('c', ''), '7': ('o', ''), '8': ('e', ''),
 '10': ('m', 'im(poner); in line 07 the 10 has a small mark above it and stands for the number ten (diez galeras)'),
 '11': ('n', ''), '13': ('o', ''), '15': ('u', 'u(na) tasa, u(rgentes)'), '17': ('iu', 'Iu(stiniano)'), '18': ('s', ''),
 '25': ('ca', ''), '26': ('ce', ''), '27': ('ci', ''), '28': ('co', ''), '30': ('ha', 'h is not written in the clear measure'),
 '40': ('ma', ''), '41': ('me', 'me in co-me-nçado; ne in di-ne-ro (line 14)'), '42': ('mi', ''), '44': ('mu', ''),
 '46': ('pe', ''), '48': ('po', ''), '49': ('pu', ''), '50': ('sa', ''), '51': ('se', ''), '52': ('si', ''), '54': ('su', ''),
 '55': ('al', ''), '56': ('el', ''), '65': ('que', ''), '68': ('to', '(buel)to'), '69': ('de', ''),
 '73': ('asi', 'asi(stiese), asi(stirian), y asi'), '80r': ('aquella', ''), '84': ('carta', ''), '88': ('correspondencia', ''),
 '95': ('como', ''), '122': ('inconveniente', ''), '135': ('negociacion', ''), '136': ('novedad', ''), '138r': ('ninguna', ''),
 '152': ('otro', ''), '169': ('qualquier', ''), '204r': ('trata', 'trata(miento) with fuz÷; trata(r) with k-'), '664': ('qui', 'a-qui'),
 'z': ('a', ''), 'n': ('a', ''), 'g': ('y', 'the word y, or i inside a word'), 'm-': ('y', ''), 'q': ('e', ''), 's': ('n', ''),
 'm': ('s', 'c in de-c-larada (line 26)'), 't': ('l', ''), 'y': ('l', 'l of hallandose, del'), 'l': ('p', 'in line 13 l 3b stands for the f of ofrecen'),
 'h': ('m', ''), 'e': ('f', ''), 'A': ('d', ''), 'u': ('g', ''), 'x-': ('r', 'r in armarlas and verse; b in sensible, d in voluntad'),
 'k-': ('r', ''), 'a4': ('z', 'the ç of començado'), 'p-': ('iu', 'Iu(stiniano)'), 'Q-': ('medio', ''), 'lam': ('aunque', ''),
 'ab2': ('tata', 'ta written twice: es-ta ta-n'), 'V_': ('venecia', ''), 'V': ('t', 'en-t-re (line 25), no bar'),
 'B_': ('subeatitud', 'Su Beatitud (51 writes Su B.d)'), 'fuz÷': ('miento', '(trata)miento'),
 'bac': ('republica', ''), 'bin': ('para', 'para is not in 51 at the places where 52 has it (51 has de or nothing)'),
 'zin': ('galera', ''), 'nuz': ('genova', ''), 'niz': ('gente', ''), 'len': ('italia', ''), 'gen': ('execucion', ''),
 'ful': ('dificultad', ''), 'viz': ('hecho', ''), 'n4': ('bien', ''),
 'o': ('', 'no value: a null'), '4-': ('', 'no value: a null (after a Venecia, before aora)'),
 '3b': ('?', 'not read: with l it stands for f in ofrecen'), '321': ('?', 'not read (end of the cipher)'), '240': ('?', 'not read (end of the cipher)'),
}
filas = {}
for g, v in LEIDO.items():
    if v is None: continue
    filas[g] = (v[0], 'visto', v[1])
# vowel + letter pairs, and z + vowel = r + vowel
for c, pat in PAUTA.items():
    for v in V:
        g = v + c; val = pat.format(v=v)
        if g in usos and g not in filas: filas[g] = (val, 'visto', '')
        elif g not in filas: filas[g] = (val, 'regla', '')
for v in V:
    g = 'z' + v
    if g not in filas: filas[g] = ('r' + v, 'visto' if g in usos else 'regla', '')
for base, c in SERIE.items():
    for i, v in enumerate(V):
        g = str(base + i)
        if g not in filas: filas[g] = (c + v, 'visto' if g in usos else 'serie', '')
for i, v in enumerate(V):
    g = str(55 + i)
    if g not in filas: filas[g] = (v + 'l', 'visto' if g in usos else 'serie', '')
faltan = [g for g in usos if g not in filas]
out = ['group\tvalue\tsource\tuses_in_52\tnote']
orden = lambda g: (0, int(g.rstrip('r')), g) if g.rstrip('r').isdigit() else (1, 0, g)
for g in sorted(filas, key=orden):
    v, s, n = filas[g]; out.append(f'{g}\t{v if v else "-"}\t{s}\t{usos.get(g, 0)}\t{n}')
(raiz / 'analisis' / 'tabla.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(filas), 'rows;', sum(1 for f in filas.values() if f[1] == 'visto'), 'seen;', 'groups of 52 without a value:', faltan)
