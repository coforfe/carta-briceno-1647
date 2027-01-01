# Dos cartas en cifra de Antonio Briceño Ronquillo a Felipe IV, Génova, 26 de marzo de 1647

*Archivo General de Simancas, Estado, legajo 3602 (Génova), piezas 52 y 84, con sus copias en claro 51 y 83.*

[English](README.md)

**Forma parte de la serie [Cartas en cifra](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

| | |
|:--|:--|
| **Piezas en cifra** | EST,LEG,3602,52 ([PARES 3685417](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3685417)) y 3602,84 ([PARES 3686097](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3686097)): «Duplicado cifrado de carta de Antonio Briceño Ronquillo», 1647 |
| **Copias en claro de la época** | 3602,51 ([PARES 3685406](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3685406)) y 3602,83 ([PARES 3686084](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3686084)), del mismo día |
| **Clave** | La de Oñate en Nápoles, 1648, que rehízo Craig Vander Galien (Cyphersolver, `targets/onate1648`, aviso #1477). **No es una clave nueva.** |
| **Grupos copiados** | 502 (pieza 52) y 522 (pieza 84) |
| **Prueba en la pieza apartada (84 frente a 83)** | 0,770 con la copia tal como se guardó; 0,793 tras corregir por su forma un signo repetido. Resultado **débil**: el umbral, escrito antes, era 0,80. Ninguna de las 200 claves barajadas pasa de 0,307. |
| **Palabras enteras** | 84 con la tabla congelada: 169 de 231 (73,2 %). 52: 202 de 222 (91,0 %). Las dos, con los valores añadidos después: 406 de 453 (89,6 %). Con la copia v2 (dos signos corregidos en la imagen): 408 de 453 (90,1 %). |
| **Aviso en Cyphersolver** | [#5967](https://github.com/dbourdeau/cyphersolver/issues/5967) |

## Lo que dicen

Lectura completa en español y traducción al inglés en [`resultados/lectura.md`](resultados/lectura.md).

- **Pieza 52.** Rafael Giustiniani ha vuelto de Venecia con una carta para la República de Génova en la que Venecia le da el tratamiento de «Serenísima», aunque todavía no la ha entregado. Venecia pide a Génova que la ayude con sus galeras y ofrece a cambio interceder ante el papa por la Sala Regia. Génova había hablado de dar diez galeras para el verano, pero ahora se echa atrás: no tiene dinero ni gente y no quiere quedarse sin defensa. Briceño cree que la negociación acabará mal y que las dos repúblicas quedarán más enfrentadas.
  > «… ha de quedar entre las dos Repúblicas más rota la correspondencia y más declarada la mala voluntad que aquella tenía con esta.»
- **Pieza 84.** Noticias de Francia:
  - el príncipe de Condé pasa a Cataluña y se cree que sitiará Tortosa;
  - en Tolón la armada se apresta despacio, a la espera de las remesas de Lyon;
  - las galeras francesas que iban a Porto Longone esperan en las islas de Santa Margarita;
  - Elba y Piombino se refuerzan;
  - Harcourt podría embarcar y La Meilleraye ir al Piamonte;
  - los franceses cuentan con la paz del Imperio para mandar tropas a Italia.

**Quién escribe.** Antonio Briceño Ronquillo, «embajador interino en Génova», según las fichas de PARES. Escribe a Felipe IV. Sus cartas de 1645 son la [carta de Briceño de 1645](https://github.com/coforfe/carta-briceno-1645).

## Qué está comprobado, qué es inferido y qué no está verificado

**Comprobado** (visto en el visor de PARES el 1 de enero de 2027, o medido aquí y repetible):
- 52 y 84 son los duplicados en cifra de 51 y 83: mismo día, mismo asunto, mismo orden de frases.
- **La tabla se rehízo solo con 52 frente a 51** y se congeló (commit a3499ec) antes de copiar 83.
- Después se comparó con las 85 tablas de claves de Cyphersolver fechadas entre 1640 y 1652 (`resultados/comparacion_claves.tsv`).
  - La de `onate1648` da el mismo valor en 71 de los 74 grupos que tienen las dos.
  - Ninguna otra pasa de 2. Entre ellas están `juanjose1650`, `cardenas1650` (tablas A y B), `genes1643`, `briceno1645`, `albornoz1646` y `albornoz1648` y `ronquillo1645`.
  - Las tres diferencias, vistas otra vez en la imagen el 1 de enero de 2027 (aviso #5967):
    - **7: variante.** Es un 7 cruzado, visto en 52, renglones 13 y 17. Vale «o» las tres veces (*se ofrecen*, *podría ofrecer*, *Piombino*). En onate1648 vale «d».
    - **`m`: son dos signos.** El que vale «s» es una m del revés (ɯ), con los trazos abiertos por arriba: visto en 52, renglones 02, 03, 17 y 26, y en 84, renglón 18. El de *declarada* (52, renglón 26) es una m normal, y vale «c», como en onate1648. Así que *declarada* no es un desliz. Los demás «m» que valen «s» no se han mirado uno a uno, y la copia aún no los separa.
    - **17: no hay diferencia.** Es la I de *Iustiniano*, y la I y la J son la misma letra.
    - **`tac`: variante.** Se ve claro en 84, renglón 26: «no tac sido posible», *no haviendo sido posible*. En onate1648 vale «tra».
- Prueba en la pieza apartada (`resultados/prueba.md`), con la medida escrita antes en `resultados/protocolo.md`:
  - 0,770 con la copia de 84 tal como se guardó antes de la tabla;
  - 0,793 tras cambiar «16» por «ib» en diez sitios, por la forma del signo;
  - la mejor de 200 claves barajadas da 0,307;
  - el control positivo (`briceno1645`) da 0,937.
  - Queda por debajo de 0,80 y es un resultado **débil**. Casi todo lo que falta son palabras del nomenclátor que no salen en 52 (Condé, Cataluña, Puerto, Piamonte, Imperio…), no valores equivocados.
- Recuento por palabras enteras (`resultados/recuento.md`): las cifras de la tabla de arriba.
- **Copia v2** (`transcripcion/correcciones_imagen_v2.tsv`). Dos signos que copiamos «x-» son la «A» mayúscula (= d): 52, renglón 27 (*voluntad*), y 84, renglón 25 (*calidad*). Con ella, 203 de 222 en 52 y 205 de 231 en 84 (`resultados/recuento_v2.md`).
- **Dónde difieren la cifra y la copia en claro** (`resultados/diferencias.md`), palabra por palabra. En 52 hay siete deslices del que cifró, cuatro de ellos `ot` (do) por `ox` (no); cinco se han visto en la imagen. Hay además cuatro sitios en que el texto es otro y tres dudas de nuestra copia. En 84 hay dos deslices, cuatro sitios con otro texto, cinco dudas de copia y *aunque*, sin explicar.

**Inferido** (con su motivo):
- 34 valores añadidos o corregidos después de la prueba (`analisis/tabla_adiciones.tsv`), cada uno con su motivo. Salen casi todos del contexto de 84 frente a 83. Siete coinciden con la tabla de onate1648: 17 j, 72 aviso, `gle` Francia, 202 todo, `boc` Príncipe, `duq` mucha y `d` b. Uno no coincide: `tac`, que aquí es «haviendo» y allí «tra» (visto en la imagen).
- 4, 3 y 300 van en cifras dentro de la cifra y son números.
- Las copias en claro no son copia literal de la cifra. La cifra de 52 dice «para la Sala Regia», «una tasa» y «sintiendo Venecia»; la de 84 dice «4 baxeles con gente» y no nombra Barcelona.
- La misma cifra se usaba en Génova en marzo de 1647 y en Nápoles en 1648. Puede ser una cifra general de los ministros de Italia, pero no lo hemos comprobado.

**NO VERIFICADO:**
- El contexto. Que Condé sitió Lérida, y no Tortosa, de mayo a junio de 1647 lo recogen [el Royal Collection Trust](https://militarymaps.rct.uk/thirty-years-war-1618-48/siege-of-lerida-1647-lerida/en-catalogne) y la [Wikipedia](https://en.wikipedia.org/wiki/Louis,_Grand_Cond%C3%A9). La guerra de Candia (1645-1669) explica que Venecia buscara galeras ([Wikipedia](https://en.wikipedia.org/wiki/Cretan_War_(1645%E2%80%931669))). El asunto de los honores reales de Génova y de la Sala Regia lo estudia O. Pastine, pero no lo hemos leído.
- La identidad de «la Millare» (La Meilleraye) y de «Arcourt» (Harcourt) se deduce de la forma del nombre.
- Los cuatro pares restantes con la misma clave (56/55, 72/71, 74/73 y 78/77) no se han leído.
- Nadie con formación en paleografía ha revisado las copias ni la lectura.

## La clave

Es una cifra silábica con nomenclátor:
- pares vocal + letra en serie: `ab eb ib ob ub` = ta te ti to tu; `at et it ot` = da de di do; `ax ex ix ox` = na ne ni no; `ed ad od id ud` = en an on in un;
- `z` + vocal = r + vocal, y vocal + `z` = l + vocal;
- números en bloques de cinco: 25-29 ca…cu; 30 ha; 40-44 ma…mu; 45-49 pa…pu; 50-54 sa…su;
- números y grupos de tres letras para palabras: 65 que, 122 inconveniente, 204 trata, `bac` república, `zin` galera, `bin` para.

Ejemplo, renglón 02 de la pieza 52:

| `ot` | `z` | `em` | `ab` | `bac` | `65` | `73` | `m` | `ib` | `q` | `51` |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| do | a | es | ta | república | que | asi | s | ti | e | se |

*(proponien)do a esta República que asistiese.*

La tabla está en [`analisis/tabla.tsv`](analisis/tabla.tsv), congelada. Los valores añadidos después de la prueba, en [`analisis/tabla_adiciones.tsv`](analisis/tabla_adiciones.tsv).

## Cómo se hizo

1. Escribir el protocolo antes de dar ningún valor (`resultados/protocolo.md`, commit 3bc9fe8).
2. Copiar la cifra de 52 y 84 por la forma de los signos (commit f666a83).
3. Copiar la carta en claro 51 (commit d54ba81).
4. Rehacer la tabla con 52 frente a 51, con ayuda de un programa de alineación (`analisis/alinear.py`), y congelarla (commit a3499ec). Antes se corrigieron cinco signos de 52 al volver a mirar la imagen (`transcripcion/correcciones.md`).
5. Copiar 83 y hacer la prueba en 84 (`analisis/prueba.py`).
6. Compararla con todas las claves publicadas de 1640-1652 (`analisis/comparar_claves.py`).
7. Añadir valores con su motivo y contar palabras (`analisis/recuento.py`).

Para repetirlo: `python3 -I analisis/prueba.py .` y `python3 -I analisis/recuento.py .`

## Lo que es de otros

- **La clave es de Craig Vander Galien** (Cyphersolver, `targets/onate1648`, aviso #1477; [su edición](https://github.com/CraigVG/onate-1648-4136-cipher), CC BY 4.0). Aquí se encontró la misma tabla sin mirarla, y solo se aplica a otras cartas.
- Charles Bartenbach V leyó con ella las cartas 4135 y 4137 de Oñate (PR #1535).
- Brice Dudout ya señaló que «3602,56/55» tiene su texto en claro y que la cifra de 1647 no es la de 1643 (`targets/genes1643/NOTES.md`).
- Las imágenes son del Archivo General de Simancas y se ven en PARES. No se reproducen.

## Archivos

- `transcripcion/`: copias de la cifra (52 y 84; v1 y v2), de las cartas en claro (51 y 83) y correcciones.
- `analisis/`: programas, tabla congelada y valores añadidos.
- `resultados/`: protocolo, prueba, recuento (v1 y v2), diferencias entre cifra y claro, comparación con otras claves, descifrado completo y lectura.
- `datos/PROCEDENCIA.md`: de dónde sale cada cosa.

## Licencia

Textos y tablas: CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Código: MIT (`LICENSE`). Imágenes: Ministerio de Cultura, Archivo General de Simancas, vía PARES. Cita: Carlos Ortega (coforfe) con Claude, 2027.
