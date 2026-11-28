# Sharp Lower Bounds, Parseval Separation, Universal 2-Adic Parity Boosts, and Structural Exponent-Breaking for the Sum-of-Square-Roots Problem ($k = 3$ and General $k$) — Version 2

[![Lean 4 & Paper CI](https://github.com/ivan-fr/ssr-k3-lower-bounds-v2/actions/workflows/ci.yml/badge.svg)](https://github.com/ivan-fr/ssr-k3-lower-bounds-v2/actions/workflows/ci.yml)

**Author:** Ivan Besevic (ESIEE-IT, France — ORCID [0009-0004-4124-1465](https://orcid.org/0009-0004-4124-1465))  
**License:** MIT

> **Version 2 update:** Corrects the factor-of-2 general-$k$ $n$-exponent and BFMS comparison formulas from v1 (`ssr-k3-lower-bounds`), harmonizes all prose/docstrings with the Lean 4 theorem statements, adds a transparent scope comparison against the constructive upper bound $O(n^{-2k+1/2})$, and extends the Lean 4 formalization with **7 new theorems** proving universal all-$k$ even-parity $2$-adic norm divisibility ($2^{2^{2k-2}} \mid N_{\mathrm{half}}$ and $2^{2^{2k-3}} \mid Q_\pi$) and the resulting even-parity boosts for Theorems 2, 3, and 4 (25 audited Lean theorems total).

## Overview

This repository provides a **100% pure Lean 4.36.0 kernel-verified** formalization (zero `sorry`, zero `admit`, zero `native_decide`, strictly standard axioms `[propext, Classical.choice, Quot.sound]`), an independent Python numerical/2-adic checker, and the complete AMS LaTeX paper for the Sum-of-Square-Roots (SSR) separation function

$$r(n, k) = \min \left\{ \left|\sum_{i=1}^k \sqrt{a_i} - \sum_{j=1}^k \sqrt{b_j}\right| > 0 \;:\; 1 \le a_i, b_j \le n \right\}.$$

Against the classical degree-$2^{2k-1}$ half-norm / BFMS bound

$$r(n, k) \;\ge\; (2k\sqrt{n})^{-(2^{2k-1} - 1)} \;=\; (2k)^{-(2^{2k-1} - 1)} \, n^{-(2^{2k-2} - 1/2)}$$

(which evaluates to $4^{-7} n^{-7/2}$ at $k = 2$, $6^{-31} n^{-31/2} \approx 7.54 \times 10^{-25} n^{-31/2}$ at $k = 3$, and $8^{-127} n^{-127/2}$ at $k = 4$), we prove and formalize the following bounds.

## Main Theorems (All Formalized in Lean 4)

| Theorem | Lean Identifier | Statement | Improvement over Classical Half-Norm / BFMS |
| :--- | :--- | :--- | :--- |
| **Theorem 1A (Exact Global Max of $\Phi_3$)** | `SSRK3.Phi3_global_max_exact` | $\max \Phi_3(u,v) = \Phi_3(s^*) \in (5979.83, 5980)$ uniquely at $u=(s^*,s^*,s^*)$, $v=(3s^*-2,1,1)$ where $Q(s^*)=0$ | Resolves exact 31-conjugate extremum |
| **Theorem 1B (Unconditional All-$n$ $k=3$ Floor)** | `SSRK3.k3_lower_bound_all_n` | $\forall n \ge 1,\; r(n, 3) \ge \frac{1}{5981} n^{-31/2}$ (and sharp asymptotic floor $\frac{1}{(\Phi_3(s^*) + 2.2\times 10^7/n^{16})n^{31/2}}$) | **$> 2.21 \times 10^{20}\times$** sharper |
| **Theorem 1C (Even-Parity $65\,536\times$ Boost)** | `SSRK3.k3_lower_bound_even_parity` | When $\sum a_i \equiv \sum b_j \pmod 2$, $2^{16} \mid M_3$, giving $|\Delta| \ge \frac{65536}{5981} n^{-31/2} > 10.95\,n^{-31/2}$ | **$> 1.45 \times 10^{25}\times$** sharper |
| **Theorem 2A (Universal All-$k$ Parseval–AM–GM)** | `SSRK3.all_k_parseval_lower_bound` | $\forall k \ge 2, n \ge 1,\; r(n, k) \ge \frac{1}{\sqrt{e}} (2k n)^{-(2^{2k-2}-1/2)}$ | Doubly-exponential factor $(2k)^{2^{2k-2}-1/2}/\sqrt{e}$ ($6.99\times 10^{11}\times$ at $k=3$, $1.35\times 10^{57}\times$ at $k=4$) |
| **Theorem 2B (Universal All-$k$ Even-Parity $2^{2^{2k-2}}$ Boost)** | `SSRK3.all_k_parseval_even_parity_lower_bound` | When $\sum a_i \equiv \sum b_j \pmod 2$, $2^{2^{2k-2}} \mid N_{\mathrm{half}}$ (`all_m_even_parity_half_norm_div`), giving $|\Delta| \ge \sqrt{\frac{2}{e}} (k n)^{-(2^{2k-2}-1/2)}$ | Doubly-exponential factor $\sqrt{\frac{2}{e}}(4k)^{2^{2k-2}-1/2}$ ($4.58\times 10^{16}\times$ at $k=3$, $2.48\times 10^{76}\times$ at $k=4$) |
| **Theorem 3A / 3A' (Clustered / Spread-$L$ $k=3$)** | `SSRK3.k3_spread_lower_bound`, `SSRK3.k3_spread_even_parity_lower_bound` | For $a_i, b_j \in [m, m+L]$ ($n = m+L$), $|\Delta| \ge \frac{1}{3^{12}\cdot 6^{10}\cdot n^{13/2} L^9}$ (and $\frac{64}{3^{22} n^{13/2} L^9}$ under even parity) | Saves **9 powers of $n$** at $L=O(1)$ ($\Omega(n^{-13/2})$) |
| **Theorem 3B (All-$k$ Collapsed Factor Count)** | `SSRK3.all_k_spread_collapsed_count` | $N_{\mathrm{small}}(k) = \frac{1}{2}\binom{2k}{k} - \mathbf{1}_{2\mid k}\frac{1}{4}\binom{k}{k/2}^2 - 1$ ($1, 9, 25, 125, \dots$) | Exact general-$k$ spread exponent savings |
| **Theorem 4A–E (Universal All-$k$ Galois Exponent-Halving + Parity Boost)** | `SSRK3.all_k_subfield_collapse_lower_bound`, `SSRK3.all_k_subfield_even_parity_lower_bound`, `SSRK3.k3_subfield_even_parity_lower_bound` | Whenever any even-size subset $S$ has square product $\prod_{x\in S} c_x = d^2$, degree halves ($2^{2k-1}\to 2^{2k-2}$), reducing the $n$-exponent from $-(2^{2k-2}-\frac{1}{2})$ to $-(2^{2k-3}-\frac{1}{2})$ ($k=3$: $-31/2 \to -15/2$), with a $2^{2^{2k-3}}$-fold boost ($256\times$ at $k=3$) under even parity | Halves algebraic degree for all $k \ge 2$ |

## Scope & Open Gap

- Theorems 1 and 2 retain the classical half-norm $n$-exponent $-(2^{2k-2}-\frac{1}{2})$ ($-31/2$ at $k = 3$); their improvement over classical bounds lies in sharp constants (asymptotically exact for the norm method at $k=3$, plus universal $2^{2^{2k-2}}$-fold even-parity divisibility).
- A large gap remains between this generic lower-bound exponent and the constructive upper bound $r(n, k) = O(n^{-2k+1/2})$ ($O(n^{-11/2})$ at $k=3$) proved in *Breaking the Linear-Ansatz Barrier for the Sum-of-Square-Roots Problem*.
- Theorems 3 and 4 strictly break the generic exponent in structured regimes (clustered inputs / multiplicative square relations), without claiming optimality of those structured exponents.

## Repository Structure

- `lean/SSRK3/PureCertS2.lean` — Pure Lean `Init` (zero Mathlib) 4D interval tree (1,047 leaves) certifying $\Phi_3 \le 5800$ on $S \in [396/256, 2]$ via `by decide +kernel`.
- `lean/SSRK3/NormAndDegeneracy.lean` — Degree-16 norm integrality `M3_is_int`, even-parity $2^{16}$-divisibility `M3_even_parity_div_65536`, and complete Hamming-halving degeneracy elimination `k3_degenerate_lower_bound`.
- `lean/SSRK3/Phi3GlobalMax.lean` — Complete proof of `Phi3_global_max_exact` combining Case 1 ($S \le 396/256$), Case 2 (`PureCertS2` soundness), and Case 3 ($S \ge 2$ via pure AM–GM run-collapse and exact 1D quintic analysis).
- `lean/SSRK3/K3LowerBound.lean` — Perturbation transfer from $r(n, 3)$ to $\Phi_3$, all-$n$ unconditional bound, asymptotic sharp floor, and even-parity $65\,536$-fold boost.
- `lean/SSRK3/AllKParseval.lean` — Universal Parseval identity, pure-polynomial all-$m$ half-norm integrality, universal even-parity $2$-adic norm divisibility (`prod_signed_sqrt_even_sum_div`, `all_m_even_parity_half_norm_div`), and Theorems 2A & 2B for all $k \ge 2$.
- `lean/SSRK3/SpreadAndSubfield.lean` — Theorems 3A, 3A', 3B, and 4A–E (unconditional $|A_i^2-B_j^2|\le 6L$, even-parity spread boost, Vandermonde collapsed-factor count, pure-polynomial quarter-norm integrality, and universal even-parity quarter-norm divisibility & boost).
- `lean/check_axioms.lean` — Automated axiom audit across all 25 exported theorems.
- `scripts/verify_claims.py` — Independent Python verification of $\Phi_3(s^*)$, all $k=2..5$ table constants/ratios, sharpness of $2^{2^{2k-2}}$ and $2^{2^{2k-3}}$ divisibility, and randomized empirical checks.
- `scripts/gen_s2_cert.py` — Reproducible generator for `PureCertS2.lean`.
- `paper/SSR_K3_Lower_Bounds_v2.tex` & `paper/SSR_K3_Lower_Bounds_v2.pdf` — Complete self-contained AMS LaTeX paper.

## Verification

```bash
# 1. Lean 4.36.0 formal proofs & axiom audit (all 25 theorems)
cd lean && lake exe cache get && lake build SSRK3 && lake env lean check_axioms.lean

# 2. Independent numerical, sharpness & 2-adic verification
python3 scripts/verify_claims.py
```

Every theorem prints strictly `[propext, Classical.choice, Quot.sound]` (with `s2_cert_ok` depending on **no axioms at all**).
