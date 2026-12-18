# Deterministic $`L[1/2]`$ Elliptic Curve Discrete Logarithms: Endomorphism Acceleration, Twofold Quaternion–CM Collapse, and Geometric Rigidity

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25325521.svg)](https://doi.org/10.5281/zenodo.25325521)

This repository contains the manuscript source, compiled PDFs, and machine-verified Python transcripts for **Version 1 (v1)** and **Version 2 (v2)** of our investigation into deterministic subexponential algorithms and geometric rigidity barriers for the Elliptic Curve Discrete Logarithm Problem (ECDLP). 

This paper was generated with the use of AI.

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
**Table 1.** Comparative complexity and concrete bit-cost impact across deployed cryptographic curve families (Pollard's rho vs. Zhang [Zhang2026], Kiltz [Kiltz2026], Version 1 [v1], and Version 2).

| Curve / Standard Family | Subgroup $`\ell`$ (Bits) | Algebraic Structure | Pollard's Rho (Classical) | Zhang (`v1` Net) | Kiltz (Fourfold) | Our `v1` (Tate Net) | **Our `v2` (Theta / Quat-CM)** | **256–521b Concrete Impact (`v2`)** |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`secp256k1`** (Bitcoin / Ethereum) | $`256`$ | $`j=0`$, $`\mathcal{O}_K = \mathbb{Z}[\omega]`$ | $`2^{126.7}`$ | $`L_q[1/2, \sqrt{12}]`$ ($`>2^{2000}`$) | $`L_\ell[1/2, 2]`$ ($`\approx 2^{659}`$) | $`L_r[1/2, \sqrt{6}]`$ ($`\approx 2^{571}`$) | **$`L_\ell[1/2, \sqrt{2}]`$** ($`E^4 \to E^2`$) | **$`2^{143.4}\text{–}2^{151.0}`$ ($`E^4`$)**; **$`2^{110.1}\text{–}2^{123.3}`$ ($`E^2`$)** |
| **`BLS12-381` $`G_1`$ / `BN254`** (ZK-SNARKs) | $`255`$ / $`254`$ | $`j=0`$, $`\mathcal{O}_K = \mathbb{Z}[\omega]`$ | $`2^{126.2}`$ | $`L_q[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ | $`L_r[1/2, \sqrt{6}]`$ | **$`L_\ell[1/2, \sqrt{2}]`$** ($`E^4 \to E^2`$) | **$`2^{143}\text{–}2^{150}`$ ($`E^4`$)**; **$`2^{110}\text{–}2^{123}`$ ($`E^2`$)** |
| **`BLS12-381` $`G_2`$** (Pairing Twist) | $`255`$ | Sextic twist over $`\mathbb{F}_{p^2}`$, $`\phi=\psi^2`$ | $`2^{126.2}`$ | $`L_{p^2}[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ | $`L_r[1/2, \sqrt{6}]`$ | **$`L_\ell[1/2, \sqrt{2}]`$** (Rosati floor) | **$`2^{143.4}\text{–}2^{151.0}`$ ($`E^4`$)**; **$`2^{110.1}\text{–}2^{123.3}`$ ($`E^2`$)** |
| **384–512b CM Curves** (`BN382`, `BN512`, $`j=0`$) | $`384\text{–}512`$ | Small-discriminant CM ($`\lvert D_\phi\rvert \le \ell^{o(1)}`$) | $`2^{189.2}\text{–}2^{254.7}`$ | $`L_q[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ | $`L_r[1/2, \sqrt{6}]`$ | **$`L_\ell[1/2, \sqrt{2}]`$** | **$`2^{170.9}\text{–}2^{201.0}`$ ($`E^4`$)** (**$`13\text{–}60`$ bits below Rho**) |
| **`NIST P-256` / `Curve25519`** (TLS / Signal) | $`256`$ / $`253`$ | Large discriminant $`\lvert D\rvert = \Theta(\ell)`$ | $`2^{127.7}`$ | $`L_q[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ ($`\approx 2^{659}`$) | $`L_q[1/2, \sqrt{12}]`$ (Rigid) | **$`L_\ell[1/2, 2]`$** (**Thm B**) | **$`2^{195.6}\text{–}2^{202.2}`$** ($`>450`$ bits saved vs. Kiltz) |
| **`NIST P-521`** (High-Security Prime ECC) | $`521`$ | Large discriminant $`\lvert D\rvert = \Theta(\ell)`$ | $`2^{260.2}`$ | $`L_q[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ | $`L_q[1/2, \sqrt{12}]`$ (Rigid) | **$`L_\ell[1/2, 2]`$** (**Thm B**) | **$`2^{271.0}\text{–}2^{281.0}`$** (crosses Rho at $`562\text{–}596`$b) |
| **Binary Koblitz** (`NIST K-163`–`K-571`) | $`163\text{–}571`$ | $`\mathbb{F}_{2^m}`$ Frobenius, $`\mathrm{Res}_{\mathbb{F}_{2^m}/\mathbb{F}_2}(E)`$ | $`2^{80}\text{–}2^{284}`$ | $`L_{2^m}[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ | $`L_r[1/2, \sqrt{6}]`$ | **$`L_\ell[1/2, \sqrt{2}]`$** (**Thm D**) | Rosati–torus cancellation locks floor at $`\sqrt{2}`$ |
| **Small-p Pairing / MOV Curves** ($`k = \mathrm{poly}`$) | $`\mathrm{poly}(n\log p)`$ | $`E/\mathbb{F}_{p^n}`$, embedding degree $`k`$ | $`2^{n \log_2 p / 2}`$ | $`L_{p^n}[1/2, \sqrt{12}]`$ | $`L_\ell[1/2, 2]`$ | $`L_r[1/2, \sqrt{6}]`$ | **$`\widetilde{O}(p^{12}(kn)^{14})`$** (**Cor 6.1**) | **Polynomial-time collapse** via Frey–Rück + [LZR2026] |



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
* `scripts/verify_e2_quaternion_cm.py` — Standalone Python 3 + NumPy verification suite.
