# Exact finite checks

Run from the repository root with Python 3.10 or later. The script uses only the standard library and leaves the checkout unchanged.

```bash
python3 verification/run_all.py
```

The expected output is two lines.

```text
Verified 9 channel matrix units, 9 Bell outcomes and the seed filter, the skew blocks, and 18 qubit-memory effects.
Verified 729 weighted four-qutrit graph seeds and the connected path spectrum.
```

An incorrect identity causes a nonzero exit. The runner requires assertions to be enabled. All entries are integers or exact rational numbers, with no numerical tolerance.

| Calculation | Finite evidence |
| --- | --- |
| Channel matrix units | The three antisymmetric generators give the stated Werner–Holevo map on all nine matrix units. Linearity gives the map on any single-qutrit input. |
| Bell measurement and filter | Exact overlaps establish an orthonormal nine-state basis. For the canonical outcome, the calculation proves the filter contraction and product with the conditional channel matrix, giving success weight $`1/12`$ on the full input. Grouping Bell labels verifies the stated finite-message constructions. |
| Skew blocks | Each diagonal coefficient term has the claimed support in the correlated sector and the three two-dimensional exchange sectors. Two generators share a single line across the first arrival cut. A product branch has rank four. |
| Qubit-memory measurement | The 18 effects sum to the identity. Each raw branch Gram matrix has eigenvalues $`0,1,2`$ of multiplicities three, four, and two, determined by a cubic identity and two traces. This gives rank six and a conditional spectrum with weights $`1/4`$ twice and $`1/8`$ four times. |
| Four-use graph seeds | An integer Fourier sum evaluates all $`3^6`$ weighted graphs. The connected path has scaled squared singular values $`9/16`$, $`9/4`$, and $`63/16`$, with multiplicities 64, 13, and 4. |

The graph counts group each seed by Schmidt rank on the central cut and the minimum of its scaled squared singular values.

| Central Schmidt rank | Minimum $`0`$ | Minimum $`9/16`$ |
| ---: | ---: | ---: |
| 1 | 5 | 4 |
| 3 | 136 | 152 |
| 9 | 120 | 312 |

The [four-use argument](../science/longer-blocks.md) derives the spectrum from the graph-state expansion and explains how to measure the connected path with one carried qutrit. The census establishes the optimum among the enumerated graph seeds. The global four-use optimum remains open.

The [scientific account](../science/README.md) proves the general statements. In particular, unitary congruence extends the Bell seed to the other outcomes and reduces an arbitrary coefficient matrix to its singular-value form. The rank and completeness arguments cover arbitrary POVMs, arbitrary receiver instruments, and the cut in a sequential monitor. The capacity claims use coding and converse arguments beyond the finite branch spectra.
