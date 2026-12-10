# Six exact minima for the factor-increment product problem

Prepared for Yusuke Saito with OpenAI Codex · 10 December 2026 · **Unrefereed computational note**

[Paper (PDF)](paper/main.pdf) · [Paper source](paper/main.tex) · [Completeness proof](PROOF.md) · [Machine-readable witnesses](data.json)

[Prime Puzzles 830, Q2](https://www.primepuzzles.net/puzzles/puzz_830.htm) asks for the smallest product of factors at least 2 for which adding one to every factor multiplies the product by a prescribed integer. The six proposed upper bounds in the table are **already published**: Emmanuel Vantieghem reported the last four, and Bas van Dorst improved the first two ([Puzzle 1288, item 52](https://www.primepuzzles.net/puzzles/puzz_1288.htm)). Van Dorst's [public writeup](https://github.com/basvandorst/praime/blob/main/writeup/830.md) also reports an exhaustive search matching all six values, but its printed validation script checks the first two witnesses rather than reproducing that search. The editor's account of item 52 leaves minimality unproved. Here two fully specified, executable integer searches independently verify all six minima and enumerate every attaining multiset. This answers Q2 as stated; it neither proves a formula for general multipliers nor establishes publication priority.

| Multiplier | Least product | Number of attaining unordered factorizations |
|---:|---:|---:|
|2012|35,757,277,839,360|1|
|2013|174,142,586,880|2|
|2014|905,541,451,776|1|
|2015|232,190,115,840|1|
|2016|483,729,408|1|
|2017|975,198,486,528|1|

For 2013 the two lists consist of thirteen 2s with eight 3s, 54 and 60; or thirteen 2s with seven 3s, 4, 10 and 243.

## Reproduce

From this directory, with Python 3.9+ and Node.js 18+ (no packages, network or random seeds):

```sh
python3 test_small.py
python3 solve.py
node crosscheck.js
```

The checks enumerate *all* solutions with product at most each published bound; they do not discard smaller solutions by presuming the answers. Expected solution identities are checked only after searching. All factors, products and comparisons in the searches use exact integers. Compile the paper from `paper/` using `pdflatex main.tex`.

**Disclosure.** OpenAI Codex (Astra) assisted in deriving the two searches, writing and running the code, and drafting the note. The cross-check is a second implementation in this project, not outside peer review. No claim of endorsement by the puzzle authors, independent third-party replication or confirmed priority.

Code: [MIT](LICENSE). Manuscript and original prose: [CC BY 4.0](LICENSE-docs).
