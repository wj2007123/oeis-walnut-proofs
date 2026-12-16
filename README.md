# Automated Proofs of OEIS Conjectures Using Synchronized Automata and Walnut 8

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25286367.svg)](https://doi.org/10.5281/zenodo.25286367)

**English** | [简体中文](README_zh.md)

Complete, self-contained, machine-checked **Walnut 8** proofs resolving several open conjectures in the On-Line Encyclopedia of Integer Sequences (OEIS), including greedy and complementary sequence conjectures by **N. J. A. Sloane**, **Clark Kimberling**, and **Peter Kagey**, as well as Fibonacci-synchronized generalized Hofstadter nested recurrences.

📄 **Full Technical Report (8 pages, PDF):** [`paper/walnut_oeis_proofs.pdf`](paper/walnut_oeis_proofs.pdf) (LaTeX source: [`paper/walnut_oeis_proofs.tex`](paper/walnut_oeis_proofs.tex))

## Summary of Certified Theorems (83/83 Walnut `TRUE`, ~2s total)

| Walnut Script | OEIS Sequences | Base | Automaton States | Key Results Proved |
| :--- | :--- | :---: | :---: | :--- |
| [`01_A328190_A328196.walnut`](walnut_scripts/01_A328190_A328196.walnut) | **[A328190](https://oeis.org/A328190), [A328196](https://oeis.org/A328196)** | `msd_2` | 22 | Resolves Sloane's Nov 04–06, 2019 conjectures (including **lexicographical earliestness**) & Peter Kagey's slopes $5/4, 5/2$; clarifies the omitted *"distinct first differences"* condition in A328190's title. |
| [`02_A297469_A298468.walnut`](walnut_scripts/02_A297469_A298468.walnut) | **[A297469](https://oeis.org/A297469), [A298468](https://oeis.org/A298468), [A047218](https://oeis.org/A047218)** | `msd_2` | 11, 10, 8 | Resolves Sloane's Nov 05, 2019 & Kimberling's 2018 conjectures for the 3-sequence greedy `mex` complementary system; clarifies Kimberling's 1-indexed offset in bounds (1) and (3). |
| [`03_A060144.walnut`](walnut_scripts/03_A060144.walnut) | **[A060144](https://oeis.org/A060144), [A001950](https://oeis.org/A001950), [A003849](https://oeis.org/A003849)** | `msd_fib` | 8, 9 | Resolves Sloane's Mar 29, 2025 conjecture on the RUNS transform of $\lfloor n/\phi^2 \rfloor$: $r(0)=3$ and $r(k) = \text{A001950}(k+1)-\text{A001950}(k) = 3 - F[k-1]$ for all $k \ge 1$. |
| [`04_A163801_A163873.walnut`](walnut_scripts/04_A163801_A163873.walnut) | **[A163801](https://oeis.org/A163801), [A163873](https://oeis.org/A163873), [A005206](https://oeis.org/A005206)** | `msd_fib` | 26, 40 | Proves Fibonacci-synchronization, exact multiplicity $\{1,3\}$, contiguous $(m,m,m)$ vs. interrupted $(m,m+1,m,m)$ triple structure, absence of value $1$ in A163873, and $|a(n) - \text{A005206}(n)| \le 1$. |

## How to Reproduce Every Proof Independently

1. Clone and build **Walnut 8** from [Walnut-Theorem-Prover/Walnut](https://github.com/Walnut-Theorem-Prover/Walnut) (requires JDK 17+).
2. Run the standalone verifier (Python 3.10+, standard library only):
   ```bash
   python verify_all.py --walnut-dir /path/to/Walnut
   ```
   *(Or manually copy `automata/*.txt` into `Walnut/Automata Library/` and run each script in `walnut_scripts/` inside Walnut.)*

All **83/83** first-order `eval` predicates return `TRUE` in under 2 seconds on a standard laptop CPU.

## Repository Contents

- `automata/` — The 8 certified Walnut 8 DFA files (`.txt`)
- `walnut_scripts/` — Pure, dependency-free Walnut 8 proof scripts (`.walnut`)
- `oeis_supporting_files/` — Single-file self-contained text proofs formatted for direct OEIS archival
- `paper/` — Technical report (`walnut_oeis_proofs.pdf` and `walnut_oeis_proofs.tex`)
- `verify_all.py` — Standalone one-command automated verifier

## Citation

If you reference these proofs or automata, please cite:

```bibtex
@software{ji_2026_oeis_walnut,
  author       = {Ji, Wangkailai},
  title        = {Automated Proofs of OEIS Conjectures Using Synchronized Automata and Walnut 8},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {10.5281/zenodo.25286367},
  url          = {https://doi.org/10.5281/zenodo.25286367}
}
```

## License

MIT License (see [`LICENSE`](LICENSE)).
