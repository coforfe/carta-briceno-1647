# Protocol, written before any value is assigned (1 January 2027)

## What is known before starting
- 3602,52 is a cipher duplicate. It opens in clear: «En carta de 28 de febrero di quenta a V.M. como havia o…».
- 3602,51 is a letter in clear from Briceño with the same opening, the same day and the same subject.
- Only the first 40 groups of 52 were read, to compare them with six published keys; none fits (`datos/PROCEDENCIA.md`).
- The first images of 83 and 84 were seen only as thumbnails (about 170 px wide), to see where the cipher is. No sign and no word of them was read.

## Plan
1. **Copy the cipher** of 52 and of 84 by shape (`transcripcion/cifra_52.txt`, `cifra_84.txt`), and commit both before any value is assigned.
2. **Copy the clear text** of 51 (`transcripcion/claro_51.txt`). It is the learning text.
3. **Build the table** from 52 against 51 only (`analisis/tabla.tsv`), and commit it. After that commit it is frozen.
4. **Copy the clear text** of 83 (`transcripcion/claro_83.txt`) only after the table is frozen.
5. **Held-out test:** apply the frozen table to 84 and compare the result with 83.

## Held-out test (84 against 83)
- Both texts are normalised: lower case, no accents; u=v, i=j=y; h dropped; ç=z; double letters made single; spaces and punctuation dropped.
- A sign with no value in the frozen table gives nothing. A null gives nothing.
- **Measure:** the letters of the cipher part of 83 that the table's output matches, in order. This is the sum of the matching blocks from Python's `difflib.SequenceMatcher`, with autojunk off, divided by the number of letters of the cipher part of 83.
- **Control 1, shuffled keys:** the values of the frozen table shuffled among its signs, 200 times, seed 1647.
- **Control 2, positive control:** the same measure on Cyphersolver's `briceno1645` copy, key and text of the time. It is expected to be high.
- **Pass:** at least 0.80, and above every shuffled key.
- **Refuted:** under 0.60, or not above the best shuffled key.
- **In between:** reported as weak. The table is not changed to pass.

## Count
- Whole words of the cipher part of 52 and of 84.
- A word counts as read when the output of the frozen table, normalised, equals the word of the clear text.
- Three figures:
  - (a) 84 with the frozen table (held out);
  - (b) 52 (learning);
  - (c) both, after any value added once the test has been run. Each added value is listed with its reason.
