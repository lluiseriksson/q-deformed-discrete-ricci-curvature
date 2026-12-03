# Exact Discrete Ricci Curvatures, Local Bose–Mesner Bakry–Émery Saturation, Erbar–Maas Entropic Curvature, and Non-Asymptotic MLSI Across All Five $q$-Deformed Classical Association Schemes

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
**License:** Manuscript CC-BY-4.0 (`paper/`); Code & Lean 4 formalization MIT (`LICENSE`).

## Overview

This repository provides the complete manuscript, standalone zero-Mathlib **Lean 4.36.0** constructive formalization, **AST-audited zero-float SymPy/Python** exact verification suite, and reproducible exploratory numerics for:

> *Exact Discrete Ricci Curvatures, Local Bose–Mesner Bakry–Émery Saturation, Erbar–Maas Entropic Curvature, and Non-Asymptotic MLSI Across All Five $q$-Deformed Classical Association Schemes*

Using the unnormalized adjacency Laplacian $\Delta = A - kI$ (with spectral gap $\lambda_1 = k - \theta_1$), we establish four unified theorems across all five $q$-deformed classical distance-regular families—**Bilinear Forms** $\mathrm{Bil}_q(d, e)$, **Grassmann** $J_q(n, k)$, **Alternating Forms** $\mathrm{Alt}_q(n)$, **Hermitian Forms** $\mathrm{Her}_{q^2}(n)$, and **all six Dual Polar families** ($B_d(q), C_d(q), D_d(q), {}^2D_{d+1}(q), {}^2A_{2d}(r), {}^2A_{2d-1}(r)$)—unifying the classical $q = 1$ Hamming and Johnson graphs:

1. **Theorem 1 (Universal Amply-Regular Bakry–Émery Schur Formula & Exact $q$-Deformed Saturation):**
   For every amply regular graph $(k, a_1, c_2)$, the Bakry–Émery $\Gamma_2$-Schur complement on $N_1(x)$ is $2S = (k + \tfrac{a_1}{2})I - 2A_1 + J - \tfrac{2}{c_2} B B^\top$, with constant-vector eigenvalue $2 + \tfrac{a_1}{2}$. Exact closed-form local Bose–Mesner diagonalization proves exact Bakry–Émery saturation $\kappa_{\mathrm{BE}}(\infty) = 2 + \tfrac{a_1}{2}$ across **all five $q$-deformed families** for all prime powers $q \ge 2$ and all dimensions, together with **exact Einstein isotropy** $2S(\mathrm{Her}_4(n)) \equiv 2I$ at $q = 2$ for every $n \ge 2$.
2. **Theorem 2 & Corollary 2.2 (Exact Erbar–Maas Entropic Ricci Curvature & Non-Asymptotic Otto–Villani Quartet):**
   For every finite $\mathbb{F}_q$-vector-space Cayley graph $(V, S)$ with $\mathbb{F}_q^* S = S$ and closed non-collinear triangle symmetry $T_s = T_{-s}$, an explicit pairing bijection $\sigma_s : S \xrightarrow{\sim} S$ decomposes the Erbar–Maas Bochner functional into reverse edges ($+2$), all $a_1$ common-neighbor triangles ($+\tfrac{a_1}{2}$), and commuting 4-cycles ($\ge 0$). Joint concavity of the logarithmic mean yields $\kappa_{\mathrm{EM}} \ge 2 + \tfrac{a_1}{2} = \kappa_{\mathrm{BE}}(\infty)$ unconditionally for all $\mathrm{Bil}_q(d, e)$, $\mathrm{Alt}_q(n)$, and $\mathrm{Her}_{q^2}(n)$ ($\forall q \ge 2$), immediately giving non-asymptotic Modified Log-Sobolev $\alpha_{\mathrm{MLSI}} \ge 4 + a_1$, Talagrand $T_2$, discrete HWI, and sharp $O(\tfrac{k}{4 + a_1}\log\log|V|)$ mixing times.
3. **Theorem 3 (Exact Lin–Lu–Yau Curvature via Unified Class-2 Bipartite Degree):**
   Across all five families, the exact same Class-2 entry $d_{\mathrm{bip}} = (BB^\top)_{\mathrm{Class\,2}} \ge 1$ ($q^2 - q + 1$, $q^2$, $q^4 - q^3 + q$, $q^2 - q - 1$, $q$) establishes Hall regularity on $(S_x, S_y)$ and proves $\kappa_{\mathrm{LLY}} = 2 + a_1$.
4. **Theorem 4 (Exact Universal Classical-Parameter Lichnerowicz Chasm & Hermitian Spectral Gap):**
   For every positive-$b$ classical-parameter DRG $(D, b, \alpha, \beta)$, $\lambda_1 - \kappa_{\mathrm{LLY}} = (b - 1)(\beta - \alpha)[D - 1]_b$, vanishing identically if and only if $b = 1$ (Hamming/Johnson Lichnerowicz sharpness) and diverging exponentially $\Theta(b^{D-1})$ for all $b \ge 2$. For negative-$b$ Hermitian Forms $\mathrm{Her}_{q^2}(n)$ ($b = -q$), $\lambda_1 = q^{2n-2}(q - 1)$ yields $\lambda_1/\kappa_{\mathrm{LLY}} = q^{2n-3}(q - 1)$.

## Four-Layer Verification Architecture

| Layer | Artifact | Scope & Result |
| :--- | :--- | :--- |
| **Layer 1 (Lean 4.36.0)** | [`lean/QDeformedDiscreteRicci.lean`](lean/QDeformedDiscreteRicci.lean), [`lean/AuditAxioms.lean`](lean/AuditAxioms.lean) | **25/25 theorems**, zero Mathlib, `-DwarningAsError=true`, pure constructive axioms `[propext, Quot.sound]` (`0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`). |
| **Layer 2 (Zero-Float SymPy)** | [`scripts/verify_q_deformed_ricci.py`](scripts/verify_q_deformed_ricci.py), [`data/verification_certificate.json`](data/verification_certificate.json) | `ZERO_FLOAT_AST_CLEAN` (`0` float violations). Exact finite graphs over $\mathbb{Q}$ (`Bil_2(2,2)`, `DualPolar_C2(2)`, `Her_4(2)`, `Grassmann_J2(4,2)`, `Alt_2(4)`), full symbolic local Bose–Mesner diagonalization for all 5 families, exact symbolic $\sigma_s$ Bochner decomposition on $K_3, K_4, \mathrm{Bil}_2(2,2), K_9 \times K_3$ over $\mathbb{F}_3^3$, and exact Lichnerowicz chasm. `master_sha256 = 60947cbc5841358665656e7638da36c15ce08cf5476eab07ab7f1da0324bfa92`. |
| **Layer 3 (Regression CI)** | [`tests/test_q_deformed_ricci.py`](tests/test_q_deformed_ricci.py), [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Automated GitHub Actions CI compiling Lean 4 + axiom audit + zero-float SymPy verifier + `pytest`. |
| **Layer 4 (Exploratory Numerics)** | [`scripts/exploratory_erbar_maas_boost.py`](scripts/exploratory_erbar_maas_boost.py), [`data/exploratory_erbar_maas_boost.json`](data/exploratory_erbar_maas_boost.json) | Floating-point adversarial optimization strictly separated from exact proofs; observes strict ordering $\kappa_{\mathrm{BE}}(\infty) \le \kappa_{\mathrm{LLY}} < \kappa_{\mathrm{EM}}^{\mathrm{obs}} < \lambda_1$ across finite $q$-deformed schemes, motivating Open Problem 2. |

## Reproducing All Verification Checks

```bash
# Layer 1: Lean 4.36.0 zero-warning compilation + constructive axiom audit
cd lean
lean -DwarningAsError=true -o QDeformedDiscreteRicci.olean QDeformedDiscreteRicci.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
cd ..

# Layer 2 & 3: AST-audited zero-float SymPy verifier + pytest
python scripts/verify_q_deformed_ricci.py
pytest -v tests/test_q_deformed_ricci.py

# Layer 4 (optional exploratory numerics):
python scripts/exploratory_erbar_maas_boost.py
```

## AI-Assisted Research Disclosure

This manuscript and its verification artifacts were produced by Lluis Eriksson using Google Antigravity (Gemini 4 Neon) for exploratory symbolic algebra, manuscript drafting, and Lean 4 / Python proof engineering. All mathematical proofs are independently verified by the Lean 4.36.0 kernel (Layer 1) and exact zero-float symbolic arithmetic (Layer 2).
