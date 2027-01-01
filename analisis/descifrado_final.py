"""Write resultados/descifrado_52.txt and descifrado_84.txt: every group with the frozen table plus the values
added after the test (analisis/tabla_adiciones.tsv). Usage: python3 -I analisis/descifrado_final.py ."""
import sys
from pathlib import Path
raiz = Path(sys.argv[1]); sys.path.insert(0, str(raiz / 'analisis'))
from comun import grupos, limpio
from descifrar import tabla
T = tabla(raiz / 'analisis' / 'tabla.tsv')
for l in (raiz / 'analisis' / 'tabla_adiciones.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    g, v = l.split('\t')[:2]; T[g] = '' if v == '-' else v
for pz in ('52', '84'):
    out = [f'# 3602,{pz}: each group with the frozen table plus the values added after the test. · joins groups; [x] = no value; ∅ = null or stop.']
    cur, lin = None, []
    for n, g in grupos(raiz / 'transcripcion' / f'cifra_{pz}.txt') + [(None, None)]:
        if n != cur and cur is not None: out.append(cur + '\t' + '·'.join(lin)); lin = []
        cur = n
        if g:
            v = T.get(limpio(g)); lin.append('[' + g + ']' if v is None else (v if v else '∅'))
    (raiz / 'resultados' / f'descifrado_{pz}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('\n'.join(out[1:]))
