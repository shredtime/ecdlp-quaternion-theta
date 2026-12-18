# Deterministic $`L[1/2]`$ Elliptic Curve Discrete Logarithms: Endomorphism Acceleration, Twofold Quaternion–CM Collapse, and Geometric Rigidity

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25325521.svg)](https://doi.org/10.5281/zenodo.25325521)

This repository contains the manuscript source, compiled PDFs, and machine-verified Python transcripts for **Version 1 (v1)** and **Version 2 (v2)** of our investigation into deterministic subexponential algorithms and geometric rigidity barriers for the Elliptic Curve Discrete Logarithm Problem (ECDLP).

---

## Key Contributions Across Versions

### Version 1 (`v1` — Dec 17, 2026)

* **Universal Rank-κ Tate-Degeneration Law:** Proves that multi-stage operator-telescoping elliptic-net weights inside $`\mathrm{End}_{\mathbb{F}_q}(E)`$ reduce worst-case deterministic ECDLP from Zhang's $`L_q[1/2,\sqrt{12}]`$ to **$`L_r[1/2,\sqrt{6}]`$** across GLV, CM, pairing-friendly, and Koblitz curves (`secp256k1`, `BN254`, `BLS12-381` $`G_1/G_2`$), and to **$`L_q[1/2,\sqrt{3}]`$** on endomorphism-stabilized supersingular subgroups.
* **Streaming Space Collapse & Five Rigidity Theorems:** Collapses working space to $`L_r[1/2,1/\sqrt{6}]`$ ($`\approx 29\,\text{KB}`$ leading footprint at 256 bits) and proves $`c(\kappa)=\sqrt{12/\kappa}`$ is the algebraic floor of Tate-degeneration pipelines.

### Version 2 (`v2` — Dec 18, 2026)

* **Theorem A ($`L_\ell[1/2,\sqrt{2}]`$ via Deuring-Lifted $`\pi_\ell`$-Pullback):** Replaces scalar pullback $`[\ell]`$ ($`\deg=\ell^2`$) with Minkowski-reduced prime-ideal annihilators $`\pi_\ell=a+b\phi`$ ($`\deg=c_0\ell`$) lifted via Deuring's canonical CM lift $`\widetilde{E}/W(k)`$, paired with native $`\mathcal{O}_K`$ Canonical Number System (CNS) Voronoï digits and Hubbard–Stratonovich Gaussian smoothing—reaching **$`L_\ell[1/2,\sqrt{2}]`$** in $`2^{O(\sqrt{\log \ell})}`$ working space.
* **Theorems B, C & D (Complete Rigidity Closure):** Separates generic prime-field curves (`NIST P-256`) at $`L_\ell[1/2,2]`$ via Kohel–Vélu conductance complexity, and proves via separable kernel degrees ($`\deg\alpha\ge\ell`$) and Universal Rosati–Torus Cancellation ($`g_0\times\frac{1}{g_0}=1`$) that $`L_\ell[1/2,\sqrt{2}]`$ is an unconditional algebraic floor across all diagonal pullback-theta architectures on $`E^g`$ and Weil restrictions $`\mathrm{Res}_{\mathbb{F}_{q^{g_0}}/\mathbb{F}_q}(E')`$.
* **Theorem E & Proposition 5.1 (Twofold Quaternion–CM Collapse $`E^4\rightarrow E^2`$):** Collapses fourfold theta sums on $`E^4`$ ($`\mathbb{P}^{15}`$) onto $`E^2`$ ($`\mathbb{P}^3`$ Kummer surface) for $`j=0`$ and $`j=1728`$ curves via class-number-1 maximal quaternion orders ($`\mathcal{O}_{B_{3,\infty}},\ \mathcal{O}_{B_{2,\infty}}`$). Combined with $`GL_2(\mathbb{F}_3)`$ torsion splitting and level-2 Kummer simplex pruning, concrete 256-bit `secp256k1` operation counts drop from $`>2^{600}`$ to **$`2^{143.4}\text{–}2^{151.0}`$ ($`E^4`$)** and **$`2^{110.1}\text{–}2^{123.3}`$ ($`E^2`$)**.
* **Corollary 6.1 (Extension-Field MOV Collapse):** Combines Frey–Rück / Tate pairings with fixed-characteristic polynomial-time finite-field DLP (`LZR2026`) to break polynomial embedding degrees $`k=(n\,\log\,p)^{O(1)}`$ in deterministic $`\widetilde{O}(p^{12}(kn)^{14})`$ time.

---

## Machine-Verified Transcripts (`verify_e2_quaternion_cm.py`)

Exact verification on $`E/\mathbb{F}_p:\ y^2=x^3+7`$ ($`j=0`$) confirming Theorem E and $`\Gamma_x`$-coset Heisenberg descent:

| Prime $`p`$ | Order $`\ell`$ | Annihilator $`\pi_\ell`$ | Secrets Verified | $`\lVert\Phi_x^\dagger\Phi_x-\ell I_2\rVert_\infty`$ | $`\mathbb{P}^3`$ Singular Values $`\sigma(S_2)`$ | $`\Gamma_x`$-Coset Error |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $`67`$ | $`79`$ | $`-10-3\omega`$ | $`78/78`$ ($`100\%`$) | $`2.84\times10^{-14}`$ | $`[4.6202,\,4.5266,\,4.4702,\,4.3796]`$ | $`3.42\times10^{-11}`$ |
| $`163`$ | $`139`$ | $`-13-10\omega`$ | $`138/138`$ ($`100\%`$) | $`5.68\times10^{-14}`$ | $`[4.5830,\,4.4998,\,4.4987,\,4.4170]`$ | $`7.00\times10^{-10}`$ |

---

## Repository Structure

* `v1/` — Original December 17, 2026 manuscript (`main.tex`, `main.pdf`) archived under Zenodo DOI `10.5281/zenodo.25325521`.
* `v2/` — Expanded December 18, 2026 manuscript (`v2_main.md`, `v2_main.pdf`).
* `scripts/verify_e2_quaternion_cm.py` — Standalone Python 3 + NumPy verification suite reproducing Table 1.
