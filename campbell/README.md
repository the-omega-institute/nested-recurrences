# Campbell's variable-depth recurrence

[Back to the research overview](../README.md) · [Current research status](../STATUS.md)

## Definition and solution

Set b(1)=1. For n>=2, let T_n(x)=n-b(x), start at x_0=n-1, and put

$$
b(n)=T_n^{\,b(n-1)}(n-1).
$$

The exponent means exactly b(n-1) applications of T_n. The first terms are
1, 1, 2, 3, 2, 3, 4, 5. For the unique power of three s in the indicated
interval, the complete formula is

$$
\begin{aligned}
b(n)&=\min(n-s,3s), && n\text{ even},\quad 2s\le n<6s,\\
b(n)&=\max(2s,n-3s), && n\text{ odd},\quad 3s\le n<9s.
\end{aligned}
$$

## Read the proof

**[Open the three-page proof (PDF)](note.pdf).** No software or GitHub account
is needed. Read it in GitHub's preview, or use **Download raw file** (the
download-arrow button) to save a copy for reading or printing.

The note proves global
well-definedness, the explicit power-of-three formula, the sharp four-step
transient bound, the eventual cycle classification and the asymptotic ratio
bounds for the recurrence proposed by John M. Campbell.

The main result is an explicit formula organized by powers of three. The proof
then explains why the inner orbit reaches a fixed point or a two-cycle after
at most four transient steps. The final consequences include the dilation
identity and the lower and upper asymptotic ratios.

You can send comments in the existing email thread; no GitHub workflow is
required. For the second example, continue to the
[Conway research guide](../cloitre-conway/README.md).

For the comparison with canonical Fibonacci digit encoding, read the
[scale-memory theorem](scale-memory.md). It quantifies why these short
inner cycles do not give a fixed autonomous recognizer in that encoding.

The [prefix averaging corollary](averaging.md) derives exact complete-block and prefix threshold frequencies and phase-dependent empirical laws from the proved formula. Its optional independent replay is `node verification/averaging-check.js` (177146 recurrent values and 2048 direct literal checks).

## Optional computational checks

<details>
<summary>Show verification programs, evidence and PDF build instructions</summary>

The [LaTeX source](note.tex), Python programs and recorded data support the PDF;
you do not need them to read the argument. The note remains unsigned and retains
its acknowledgements and research-practice disclosure.

With Python 3.10 or newer, from this directory:

```sh
python3 verification/check_proof.py
python3 verification/explore.py
```

Run without `-O` or `PYTHONOPTIMIZE`. Both programs use only the standard
library. The first verifies 12 table rows, 72 transitions and 146 feasible
affine transition branches by exact rational Fourier–Motzkin elimination.
The second compares 1,000,000 recursive terms with the formula and independently
performs literal nesting through 5,000 terms. Expected output is recorded in
[proof-check.json](verification/proof-check.json) and [results.json](verification/results.json).

The proof checker also records the closure interface used in the comparison
with Cloitre's five-window dynamics. The 12 orbit rows reduce to six
parity/domain endpoint templates (five distinct affine endpoint maps, since
the even- and odd-low plateau maps coincide on different domains). The
eventual phase is determined by the parity of `n`, so this family has no
independent five-phase selector. The explicit formula derives the template
from `n` and its power-of-three scale; this is a family-specific compression,
not a claim about a generic reflection window.

The sequence SHA-256, using comma-separated decimal ASCII without a trailing
comma or newline, is
`819d3a0632427cefca525a96b7d498c453586e8ae2c93882520231aad8f4a801`.

To rebuild the PDF with a standard TeX installation:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

Tectonic can also compile the source. The committed PDF is the previously
verified three-page unsigned note. The written induction and arithmetic
certificate are distinct from Lean formalization, which is not included.

</details>
