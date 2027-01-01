# Held-out test: the frozen table on 84 against 83

Letters of the cipher part of 83 (from «abisos» to «puede saber»), normalised: 1005.

| Copy of 84 | Groups | Measure | Best of 200 shuffled keys | Mean of shuffled keys |
|:-|:-:|:-:|:-:|:-:|
| copy as committed before the table (f666a83) | 522 | 0.770 | 0.307 | 0.162 |
| copy with the 16 -> ib fix (by shape) | 522 | 0.793 | 0.305 | 0.165 |

Not in the protocol, reported apart: with b = v and ce, ci = ze, zi also merged (83 writes abisos, caminaba, dezian where the key gives v and c), the measure is 0.782 (copy as committed before the table (f666a83)), 0.805 (copy with the 16 -> ib fix (by shape)).

Positive control (briceno1645: Cyphersolver copy, key and text of the time, same measure): 0.937.

Rule written before the test: pass at 0.80 or more and above every shuffled key; refuted under 0.60 or not above the best shuffled key; weak in between.

Result on the copy as committed: **weak**; with the fix by shape: **weak**.
