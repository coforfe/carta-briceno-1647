# Two cipher letters of Antonio Briceño Ronquillo to Philip IV, Genoa, 26 March 1647

*Archivo General de Simancas, Estado, legajo 3602 (Genoa), items 52 and 84, with their clear copies 51 and 83.*

[Español](README.es.md)

**Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

| | |
|:--|:--|
| **Cipher items** | EST,LEG,3602,52 ([PARES 3685417](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3685417)) and 3602,84 ([PARES 3686097](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3686097)): «Duplicado cifrado de carta de Antonio Briceño Ronquillo», 1647 |
| **Clear copies of the time** | 3602,51 ([PARES 3685406](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3685406)) and 3602,83 ([PARES 3686084](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3686084)), same day |
| **Key** | The key of Oñate at Naples, 1648, rebuilt by Craig Vander Galien (Cyphersolver, `targets/onate1648`, issue #1477). **Not a new key.** |
| **Groups copied** | 502 (item 52) and 522 (item 84) |
| **Held-out test (84 against 83)** | 0.770 on the copy as saved; 0.793 after one recurring sign was fixed by its shape. Result **weak**: the threshold, written beforehand, was 0.80. None of 200 shuffled keys goes above 0.307. |
| **Whole words** | 84 with the frozen table: 169 of 231 (73.2%). 52: 202 of 222 (91.0%). Both, with the values added afterwards: 406 of 453 (89.6%). With copy v2 (two signs corrected on the scan): 408 of 453 (90.1%). |
| **Cyphersolver issue** | [#5967](https://github.com/dbourdeau/cyphersolver/issues/5967) |

## What they say

Full Spanish reading and English translation in [`resultados/lectura.md`](resultados/lectura.md).

- **Item 52.** Rafael Giustiniani has come back from Venice with a letter for the Republic of Genoa. In it Venice gives Genoa the title of «Serenissima», though he has not yet handed it over. Venice asks Genoa to help it with its galleys and offers in return to intercede with the Pope over the Sala Regia. Genoa had talked of giving ten galleys for the summer, but now draws back: it has neither money nor men and will not be left undefended. Briceño expects the talks to fail and the two republics to end on worse terms.
  > «… ha de quedar entre las dos Repúblicas más rota la correspondencia y más declarada la mala voluntad que aquella tenía con esta.»
- **Item 84.** News from France:
  - the Prince of Condé is going to Catalonia and is expected to besiege Tortosa;
  - at Toulon the fleet is fitting out slowly, waiting for remittances from Lyon;
  - the French galleys bound for Porto Longone are waiting at the islands of Sainte-Marguerite;
  - Elba and Piombino are being reinforced;
  - Harcourt might embark and La Meilleraye go to Piedmont;
  - the French count on the peace of the Empire to send troops to Italy.

**Who writes.** Antonio Briceño Ronquillo, «interim ambassador in Genoa» according to PARES, to Philip IV. His letters of 1645: [Briceño letter of 1645](https://github.com/coforfe/carta-briceno-1645).

## What is checked, what is inferred, what is not verified

**Checked** (seen in the PARES viewer on 1 January 2027, or measured here and repeatable):
- 52 and 84 are the cipher duplicates of 51 and 83: same day, same subject, same order of sentences.
- **The table was rebuilt from 52 against 51 only** and frozen (commit a3499ec) before 83 was copied.
- It was then compared with the 85 key tables in Cyphersolver dated 1640-1652 (`resultados/comparacion_claves.tsv`).
  - `onate1648` gives the same value for 71 of the 74 groups the two tables share.
  - No other table gets more than 2. This includes `juanjose1650`, `cardenas1650` (tables A and B), `genes1643`, `briceno1645`, `albornoz1646`, `albornoz1648` and `ronquillo1645`.
  - The three differences, looked at again on the scan on 1 January 2027 (issue #5967):
    - **7: a variant.** It is a crossed 7, seen in 52, lines 13 and 17. It is «o» all three times (*se ofrecen*, *podría ofrecer*, *Piombino*). In onate1648 it is «d».
    - **`m`: two signs.** The one that is «s» is an upside-down m (ɯ), its strokes open at the top: seen in 52, lines 02, 03, 17 and 26, and in 84, line 18. The one in *declarada* (52, line 26) is a normal m, and it is «c», as in onate1648. So *declarada* is not a slip. The other «m» that are «s» were not checked one by one, and the copy does not yet tell them apart.
    - **17: no difference.** It is the I of *Iustiniano*, and I and J are the same letter.
    - **`tac`: a variant.** It is clear in 84, line 26: «no tac sido posible», *no haviendo sido posible*. In onate1648 it is «tra».
- Held-out test (`resultados/prueba.md`), with the measure written beforehand in `resultados/protocolo.md`:
  - 0.770 on the copy of 84 as saved before the table;
  - 0.793 after «16» was changed to «ib» in ten places, by the shape of the sign;
  - the best of 200 shuffled keys gives 0.307;
  - the positive control (`briceno1645`) gives 0.937.
  - This is under 0.80, so the result is **weak**. Nearly all that is missing is nomenclator words that do not occur in 52 (Condé, Cataluña, Puerto, Piamonte, Imperio…), not wrong values.
- Whole-word count (`resultados/recuento.md`): the figures in the table above.
- **Copy v2** (`transcripcion/correcciones_imagen_v2.tsv`). Two signs we had copied as «x-» are the capital «A» (= d): 52, line 27 (*voluntad*), and 84, line 25 (*calidad*). With it, 203 of 222 in 52 and 205 of 231 in 84 (`resultados/recuento_v2.md`).
- **Where the cipher and the clear copy differ** (`resultados/diferencias.md`), word by word. In 52 there are seven slips of the clerk, four of them `ot` (do) for `ox` (no); five were seen on the scan. There are also four places where the text is different and three doubts in our copy. In 84 there are two slips, four places with a different text, five copy doubts, and *aunque*, not explained.

**Inferred** (with the reason):
- 34 values added or corrected after the test (`analisis/tabla_adiciones.tsv`), each with its reason. Nearly all come from the context of 84 against 83. Seven agree with the onate1648 table: 17 j, 72 aviso, `gle` Francia, 202 todo, `boc` Príncipe, `duq` mucha and `d` b. One does not: `tac`, which is «haviendo» here and «tra» there (seen on the scan).
- 4, 3 and 300 are written in figures inside the cipher and are numbers.
- The clear copies are not literal copies of the cipher. The cipher of 52 says «para la Sala Regia», «una tasa» and «sintiendo Venecia»; the cipher of 84 says «4 baxeles con gente» and does not name Barcelona.
- The same cipher was in use at Genoa in March 1647 and at Naples in 1648. It may be a general cipher of the ministers in Italy; this has not been checked.

**NOT VERIFIED:**
- The context. That Condé besieged Lleida, not Tortosa, from May to June 1647 is reported by the [Royal Collection Trust](https://militarymaps.rct.uk/thirty-years-war-1618-48/siege-of-lerida-1647-lerida/en-catalogne) and [Wikipedia](https://en.wikipedia.org/wiki/Louis,_Grand_Cond%C3%A9). The War of Candia (1645-1669) explains why Venice wanted galleys ([Wikipedia](https://en.wikipedia.org/wiki/Cretan_War_(1645%E2%80%931669))). Genoa's royal honours and the Sala Regia are studied by O. Pastine, but we have not read that work.
- «la Millare» (La Meilleraye) and «Arcourt» (Harcourt) are identified from the form of the name.
- The other four pairs in the same key (56/55, 72/71, 74/73 and 78/77) have not been read.
- No one trained in palaeography has checked the copies or the reading.

## The key

A syllabic cipher with a nomenclator:
- vowel + letter pairs in series: `ab eb ib ob ub` = ta te ti to tu; `at et it ot` = da de di do; `ax ex ix ox` = na ne ni no; `ed ad od id ud` = en an on in un;
- `z` + vowel = r + vowel, and vowel + `z` = l + vowel;
- numbers in blocks of five: 25-29 ca…cu; 30 ha; 40-44 ma…mu; 45-49 pa…pu; 50-54 sa…su;
- numbers and three-letter groups for words: 65 que, 122 inconveniente, 204 trata, `bac` república, `zin` galera, `bin` para.

Example, line 02 of item 52:

| `ot` | `z` | `em` | `ab` | `bac` | `65` | `73` | `m` | `ib` | `q` | `51` |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| do | a | es | ta | república | que | asi | s | ti | e | se |

*(proponien)do a esta República que asistiese*: «…proposing to this Republic that it should help».

The frozen table is in [`analisis/tabla.tsv`](analisis/tabla.tsv). The values added after the test are in [`analisis/tabla_adiciones.tsv`](analisis/tabla_adiciones.tsv).

## How it was done

1. Write the protocol before assigning any value (`resultados/protocolo.md`, commit 3bc9fe8).
2. Copy the cipher of 52 and 84 by the shape of the signs (commit f666a83).
3. Copy the clear letter 51 (commit d54ba81).
4. Rebuild the table from 52 against 51, helped by an alignment program (`analisis/alinear.py`), and freeze it (commit a3499ec). Before that, five signs of 52 were corrected after looking at the image again (`transcripcion/correcciones.md`).
5. Copy 83 and run the test on 84 (`analisis/prueba.py`).
6. Compare the table with every published key of 1640-1652 (`analisis/comparar_claves.py`).
7. Add values with their reasons and count words (`analisis/recuento.py`).

To repeat: `python3 -I analisis/prueba.py .` and `python3 -I analisis/recuento.py .`

## Other people's work

- **The key is Craig Vander Galien's** (Cyphersolver, `targets/onate1648`, issue #1477; [his edition](https://github.com/CraigVG/onate-1648-4136-cipher), CC BY 4.0). Here the same table was found without looking at it, and it is only applied to other letters.
- Charles Bartenbach V read Oñate's letters 4135 and 4137 with it (PR #1535).
- Brice Dudout had already noted that «3602,56/55» has its plain text and that the 1647 cipher is not the 1643 one (`targets/genes1643/NOTES.md`).
- The images belong to the Archivo General de Simancas and can be seen in PARES. They are not reproduced here.

## Files

- `transcripcion/`: copies of the cipher (52 and 84; v1 and v2), of the clear letters (51 and 83), and corrections.
- `analisis/`: programs, frozen table and added values.
- `resultados/`: protocol, test, count (v1 and v2), differences between cipher and clear copy, comparison with other keys, full decipherment and reading.
- `datos/PROCEDENCIA.md`: where everything comes from.

## Licence

Texts and tables: CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Code: MIT (`LICENSE`). Images: Ministerio de Cultura, Archivo General de Simancas, via PARES. Cite as: Carlos Ortega (coforfe) with Claude, 2027.
