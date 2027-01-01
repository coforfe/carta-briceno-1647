# Sources

## The pieces (viewed only; no image downloaded)

AGS, Estado, legajo 3602 (Genoa, 1647). Viewed in the PARES viewer on 1 January 2027.

| Item | PARES | Images | PARES title (shortened) |
|:-:|:-:|:-:|:--|
| 3602,51 | [3685406](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3685406) | 4 | Carta de Antonio Briceño Ronquillo, embajador interino en Génova, a Felipe IV … sobre la petición que se ha hecho para que Génova … (1647-03-26) |
| 3602,52 | [3685417](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3685417) | 4 | Duplicado cifrado de carta de Antonio Briceño Ronquillo … sobre la petición que se … (1647) |
| 3602,83 | [3686084](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3686084) | 4 | Carta de Antonio Briceño Ronquillo … dando cuenta de las noticias que llegan de Fra[ncia] … (1647-03-26) |
| 3602,84 | [3686097](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3686097) | 4 | Duplicado cifrado de carta de Antonio Briceño Ronquillo … dando cuenta de las noticias … (1647-03-26) |

Same key, not used in this round: 3602,56 (3685478, 14 images) with 55 (3685466); 72 (3685889) with 71 (3685866); 74 (3685977) with 73 (3685946); 78 (3686024) with 77 (3686015).

## Earlier work searched (1 January 2027)

- Cyphersolver code search (`gh api search/code`, repo dbourdeau/cyphersolver, main at 2823b30) for "3602,52", "3602,56", "3602,72", "3602,84", "3602" and "Briceño 1647":
  - "3602,56" is only in `targets/genes1643/NOTES.md` (Brice Dudout: "3602,56/55" has its plain text in the bundle; "1647 and 1650-51 are other systems") and in search lists under `research/`;
  - the others are only in `research/sweep_2026-11_spain_nobility_aca/hits.jsonl`.
- No folder in `targets/` for Genoa 1647. No issue or pull request (issue search for Briceño 1647, "3602").
- Keys compared with the first 40 groups of 3602,52, none fits (local copies in `datos/ajenos/`, not in git; SHA-256 in brackets):
  - `briceno1645/key.tsv` [48937b1e…];
  - `albornoz1646/key.tsv` [3a040cf4…];
  - `ronquillo1645/key.tsv` [7ee01b81…];
  - `genes1638/key_K3f.tsv` [47202744…];
  - `genes1643/key_K4b.tsv` [c07bfcfa…] and `key_K4c.tsv` [953893c8…].
- Outside Cyphersolver and PARES: not searched.

## After the table was frozen (1 January 2027)

- 3602,83 (clear) copied in the PARES viewer, images 1-3, after commit a3499ec. No image downloaded.
- Positive control: Cyphersolver `targets/briceno1645/` at main 2823b30, read with `gh api` (local copies in `datos/ajenos/briceno1645/`, not in git):
  - `transcription.txt` [b30e292b…];
  - `period_text.txt` [04b82f06…];
  - `key.tsv` [48937b1e…];
  - `decode.py` [f78c0f57…].
- Comparison with other keys: every key table in the 74 `targets/` folders dated 1640-1652 (folder names with a year from 1640 to 1652), at main 2823b30f737a91f1e806b6db6c480f96c950472f. Read with `gh api`: 85 files (`key*.tsv`, `key*.json`, `*table*.tsv`, and the key files in `fuente1645/key/`, `albornoz1648/keydocs/`, `albornoz1648/onate_1648-10-20/` and `juel1647/archival_key_260610/`). Kept locally, not in git; the list and the result are in `resultados/comparacion_claves.tsv`.
- Context: two web searches on 1 January 2027 (Royal Collection Trust page on the siege of Lleida, 1647; Wikipedia pages on Condé and on the War of Candia).
