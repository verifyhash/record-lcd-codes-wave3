# New Best-Known Binary ($44 \le n \le 50$) and Ternary ($n = 24$) Euclidean LCD Codes (Wave 3)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25143045.svg)](https://doi.org/10.5281/zenodo.25143045)

## Summary

This release provides **18 explicit Euclidean linear complementary dual (LCD) codes** — **16 binary codes over $\mathbb{F}_2$** ($44 \le n \le 50$, $7 \le k \le 12$) and **2 ternary codes over $\mathbb{F}_3$** ($n = 24$, $k \in \{9, 10\}$) — that strictly improve the best-known lower bounds on $d_2(n, k)$ and $d_3(n, k)$ in the published tables of Wang, Liu, and Liu (2024, Table 6) and Li, Shi, and Liu (2024, Table 8), with zero overlap against Karabakla (2025), An, Hong, Kim, and Lim (2026), and prior VerifyHash LCD releases (`129`, `131`):

- **3 binary Euclidean LCD parameters closed to unconditional exact optimality** (attaining the general linear-code upper bound $d_{\text{linear}}(n, k)$ from Grassl's `codetables.de`, including two `+2` distance leaps):
  - **`[46, 8, 20]_2`** ($d_2(46, 8) = 20$, `+2` over `18-20` in Wang, Liu, & Liu (2024, Table 6); even binary LCD code)
  - **`[49, 9, 20]_2`** ($d_2(49, 9) = 20$, `+1` over `19-20` in Wang, Liu, & Liu (2024, Table 6))
  - **`[50, 10, 20]_2`** ($d_2(50, 10) = 20$, `+2` over `18-20` in Wang, Liu, & Liu (2024, Table 6); even binary LCD code)
- **4 additional binary Euclidean LCD parameters attaining the LCD-specific upper bound tabulated in Wang, Liu, and Liu (2024, Table 6)** (including one `+2` leap):
  - **`[47, 7, 21]_2`** (`+1` over `20-21` in Wang, Liu, & Liu (2024, Table 6); linear `codetables.de` = `22`)
  - **`[47, 8, 20]_2`** (`+1` over `19-20` in Wang, Liu, & Liu (2024, Table 6); linear `codetables.de` = `21`; even binary LCD code)
  - **`[49, 7, 22]_2`** (`+1` over `21-22` in Wang, Liu, & Liu (2024, Table 6); linear `codetables.de` = `23`)
  - **`[50, 8, 22]_2`** (`+2` over `20-22` in Wang, Liu, & Liu (2024, Table 6); linear `codetables.de` = `23`; even binary LCD code)
- **9 additional binary Euclidean LCD lower bounds strictly improved by `+1`** in Wang, Liu, and Liu (2024, Table 6):
  - **`[44, 12, 15]_2`** (`15-16`, previously `14-16`)
  - **`[45, 8, 19]_2`** (`19-20`, previously `18-20`)
  - **`[45, 10, 17]_2`** (`17-18`, previously `16-18`)
  - **`[46, 10, 18]_2`** (`18-19`, previously `17-19`; matches `codetables.de` BKLC)
  - **`[47, 9, 19]_2`** (`19-20`, previously `18-20`)
  - **`[48, 9, 19]_2`** (`19-20`, previously `18-20`)
  - **`[49, 8, 21]_2`** (`21-22`, previously `20-22`)
  - **`[49, 10, 19]_2`** (`19-20`, previously `18-20`)
  - **`[50, 9, 20]_2`** (`20-21`, previously `19-21`)
- **2 ternary Euclidean LCD lower bounds strictly improved by `+1`** in Li, Shi, and Liu (2024, Table 8) (both matching `codetables.de` BKLC lower bounds):
  - **`[24, 9, 10]_3`** (`10-11`, previously `9-11` in Li, Shi, & Liu (2024, Table 8); matches `codetables.de` BKLC `10-11`)
  - **`[24, 10, 9]_3`** (`9-10`, previously `8-10` in Li, Shi, & Liu (2024, Table 8); matches `codetables.de` BKLC `9-10`)

> **Mathematical Significance:** By Carlet, Mesnager, Tang, Qi, and Pellikaan (2018), every linear code over $\mathbb{F}_q$ ($q \ge 4$) is monomially equivalent to a Euclidean LCD code, and every linear code over $\mathbb{F}_{q^2}$ ($q \ge 3$) is equivalent to a Hermitian LCD code. Consequently, **binary Euclidean ($\mathbb{F}_2$)**, **ternary Euclidean ($\mathbb{F}_3$)**, and quaternary Hermitian ($\mathbb{F}_4$) LCD codes are the exact three finite-field regimes in which $C \cap C^\perp = \{0\}$ is algebraically nontrivial and can strictly constrain the maximum minimum distance.

---

## Algebraic Structure & Corollaries

A linear $[n, k, d]_q$ code $C \subseteq \mathbb{F}_q^n$ with generator matrix $G \in \mathbb{F}_q^{k \times n}$ is **Euclidean LCD** if and only if $C \cap C^\perp = \{0\}$, which by Massey's characterization (1992) holds if and only if $\operatorname{rank}_{\mathbb{F}_q}(G G^T) = k$ (equivalently $\det(G G^T) \neq 0$ in $\mathbb{F}_q$).

1. **Systematic Full-Support Form:** Every generator matrix in [`codes/`](codes/) is published in explicit systematic form $G = [I_k \mid A]$ with **zero zero-columns**, full rank $\operatorname{rank}(G) = k$, and verified nonsingular Gram matrix $G G^T$.
2. **Even Binary LCD Codes of Even Dimension:** Over $\mathbb{F}_2$, an even binary code ($\mathbf{1} \in C^\perp$) has a zero-diagonal symmetric (alternating) Gram matrix $G G^T$, whose rank is necessarily even; hence an even binary LCD code can exist only when $k$ is even and $\mathbf{1} \notin C$. Five records in this release — **`[46, 8, 20]_2`**, **`[46, 10, 18]_2`**, **`[47, 8, 20]_2`**, **`[50, 8, 22]_2`**, and **`[50, 10, 20]_2`** — are explicit even binary LCD codes ($k \in \{8, 10\}$) with nonsingular alternating Gram matrices ($\det(G G^T) = 1 \pmod 2$), including all three `+2` distance improvements over Wang, Liu, and Liu (2024, Table 6).
3. **Maximal-Entanglement Quantum Coding Corollary:** Because every $[n, k, d]_q$ Euclidean LCD code has Euclidean hull dimension $\dim(C \cap C^\perp) = 0$, the entanglement-assisted construction of Guenda, Jitman, and Gulliver (2018) immediately yields a maximal-entanglement $q$-ary entanglement-assisted quantum error-correcting code (EAQECC) with parameters $[[n, k, d; n - k]]_q$ (16 binary EAQECCs and 2 ternary EAQECCs `[[24, 9, 10; 15]]_3`, `[[24, 10, 9; 14]]_3`).
4. **Side-Channel & Fault-Injection Masking Corollary:** By Carlet and Guilley (2016), every binary $[n, k, d]_2$ LCD code directly defines a direct-sum masking countermeasure achieving security order $d - 1$ against side-channel probing and fault-injection attacks (up to security order **21** via `[49, 7, 22]_2` and `[50, 8, 22]_2`).

---

## Main Results: Comparison Against Published Bounds

All parameters, minimum-weight multiplicities $A_d$, Gram ranks, and determinants below are generated programmatically from [`codes/index.json`](codes/index.json) and independently verified by exhaustive enumeration over all $q^k$ codewords in [`verify_lcd_wave3.py`](verify_lcd_wave3.py).

### Binary Euclidean LCD Codes ($\mathbb{F}_2$, $44 \le n \le 50$)

| Explicit Code $[n, k, d]_q$ | Prior Bound | Gain | Updated $d_q(n, k)$ | Linear `codetables.de` | $A_d$ | $\operatorname{rank}(G G^T)$ (`det`) | Induced EAQECC | Generator Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `[44, 12, 15]_2` | `14-16` | `+1` | **15-16** (+1) | `16` | `60` | `12/12` (`det=1`) | `[[44, 12, 15; 32]]_2` | [`lcd2_44_12_15.txt`](codes/lcd2_44_12_15.txt) |
| `[45, 8, 19]_2` | `18-20` | `+1` | **19-20** (+1) | `20` | `25` | `8/8` (`det=1`) | `[[45, 8, 19; 37]]_2` | [`lcd2_45_8_19.txt`](codes/lcd2_45_8_19.txt) |
| `[45, 10, 17]_2` | `16-18` | `+1` | **17-18** (+1) | `18` | `42` | `10/10` (`det=1`) | `[[45, 10, 17; 35]]_2` | [`lcd2_45_10_17.txt`](codes/lcd2_45_10_17.txt) |
| `[46, 8, 20]_2` (even) | `18-20` | `+2` | **20 (Optimal; attains linear UB)** | `20` | `74` | `8/8` (`det=1`) | `[[46, 8, 20; 38]]_2` | [`lcd2_46_8_20.txt`](codes/lcd2_46_8_20.txt) |
| `[46, 10, 18]_2` (even) | `17-19` | `+1` | **18-19** (+1) | `18-19` | `122` | `10/10` (`det=1`) | `[[46, 10, 18; 36]]_2` | [`lcd2_46_10_18.txt`](codes/lcd2_46_10_18.txt) |
| `[47, 7, 21]_2` | `20-21` | `+1` | **21 (Attains Table 6 LCD UB)** | `22` | `23` | `7/7` (`det=1`) | `[[47, 7, 21; 40]]_2` | [`lcd2_47_7_21.txt`](codes/lcd2_47_7_21.txt) |
| `[47, 8, 20]_2` (even) | `19-20` | `+1` | **20 (Attains Table 6 LCD UB)** | `21` | `62` | `8/8` (`det=1`) | `[[47, 8, 20; 39]]_2` | [`lcd2_47_8_20.txt`](codes/lcd2_47_8_20.txt) |
| `[47, 9, 19]_2` | `18-20` | `+1` | **19-20** (+1) | `20` | `45` | `9/9` (`det=1`) | `[[47, 9, 19; 38]]_2` | [`lcd2_47_9_19.txt`](codes/lcd2_47_9_19.txt) |
| `[48, 9, 19]_2` | `18-20` | `+1` | **19-20** (+1) | `20` | `27` | `9/9` (`det=1`) | `[[48, 9, 19; 39]]_2` | [`lcd2_48_9_19.txt`](codes/lcd2_48_9_19.txt) |
| `[49, 7, 22]_2` | `21-22` | `+1` | **22 (Attains Table 6 LCD UB)** | `23` | `24` | `7/7` (`det=1`) | `[[49, 7, 22; 42]]_2` | [`lcd2_49_7_22.txt`](codes/lcd2_49_7_22.txt) |
| `[49, 8, 21]_2` | `20-22` | `+1` | **21-22** (+1) | `22` | `29` | `8/8` (`det=1`) | `[[49, 8, 21; 41]]_2` | [`lcd2_49_8_21.txt`](codes/lcd2_49_8_21.txt) |
| `[49, 9, 20]_2` | `19-20` | `+1` | **20 (Optimal; attains linear UB)** | `20` | `44` | `9/9` (`det=1`) | `[[49, 9, 20; 40]]_2` | [`lcd2_49_9_20.txt`](codes/lcd2_49_9_20.txt) |
| `[49, 10, 19]_2` | `18-20` | `+1` | **19-20** (+1) | `20` | `48` | `10/10` (`det=1`) | `[[49, 10, 19; 39]]_2` | [`lcd2_49_10_19.txt`](codes/lcd2_49_10_19.txt) |
| `[50, 8, 22]_2` (even) | `20-22` | `+2` | **22 (Attains Table 6 LCD UB)** | `23` | `76` | `8/8` (`det=1`) | `[[50, 8, 22; 42]]_2` | [`lcd2_50_8_22.txt`](codes/lcd2_50_8_22.txt) |
| `[50, 9, 20]_2` | `19-21` | `+1` | **20-21** (+1) | `21` | `34` | `9/9` (`det=1`) | `[[50, 9, 20; 41]]_2` | [`lcd2_50_9_20.txt`](codes/lcd2_50_9_20.txt) |
| `[50, 10, 20]_2` (even) | `18-20` | `+2` | **20 (Optimal; attains linear UB)** | `20` | `142` | `10/10` (`det=1`) | `[[50, 10, 20; 40]]_2` | [`lcd2_50_10_20.txt`](codes/lcd2_50_10_20.txt) |

### Ternary Euclidean LCD Codes ($\mathbb{F}_3$, $n = 24$)

| Explicit Code $[n, k, d]_q$ | Prior Bound | Gain | Updated $d_q(n, k)$ | Linear `codetables.de` | $A_d$ (Proj.) | $\operatorname{rank}(G G^T)$ (`det`) | Induced EAQECC | Generator Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `[24, 9, 10]_3` | `9-11` | `+1` | **10-11** (+1) | `10-11` | `216` (`108`) | `9/9` (`det=2`) | `[[24, 9, 10; 15]]_3` | [`lcd3_24_9_10.txt`](codes/lcd3_24_9_10.txt) |
| `[24, 10, 9]_3` | `8-10` | `+1` | **9-10** (+1) | `9-10` | `170` (`85`) | `10/10` (`det=1`) | `[[24, 10, 9; 14]]_3` | [`lcd3_24_10_9.txt`](codes/lcd3_24_10_9.txt) |

*Notes:*
- Unconditional global optimality is claimed **only** for the 3 codes (`[46, 8, 20]_2`, `[49, 9, 20]_2`, `[50, 10, 20]_2`) whose minimum distance equals the general linear-code upper bound $d_{\text{linear}}(n, k)$ from Grassl's `codetables.de` (since $d_2(n, k) \le d_{\text{linear}}(n, k)$). For the 4 codes (`[47, 7, 21]_2`, `[47, 8, 20]_2`, `[49, 7, 22]_2`, `[50, 8, 22]_2`) that equal the LCD upper bound tabulated in Wang, Liu, and Liu (2024, Table 6) while $d_{\text{linear}}(n, k) = d + 1$, we report attainment of the Table 6 LCD upper bound separately from $d_{\text{linear}}(n, k)$.
- For the three length-$(n+1)$ pairs sharing $(k, d)$ (`[47, 8, 20]_2` vs `[46, 8, 20]_2`; `[48, 9, 19]_2` vs `[47, 9, 19]_2`; `[50, 9, 20]_2` vs `[49, 9, 20]_2`), every length-$(n+1)$ code has **zero zero-columns** (full coordinate support) and strictly fewer minimum-weight codewords ($A_{20}: 62 < 74$; $A_{19}: 27 < 45$; $A_{20}: 34 < 44$).
- All 18 parameter pairs were cross-checked against Wang, Liu, and Liu (2024, Table 6), Li, Shi, and Liu (2024, Table 8 & online database `ahu-coding.github.io/code1/`), Karabakla (2025, `karabakla/code_search`), An, Hong, Kim, and Lim (2026, arXiv:2601.20600), and prior VerifyHash releases (`129`, `131`), confirming zero duplicate parameters.

---

## Exact Complete Weight Enumerators

Every weight distribution below was computed by exhaustive enumeration over all $q^k$ codewords ($2^k \in [128, 4096]$ for binary; $3^9 = 19{,}683$ and $3^{10} = 59{,}049$ for ternary):

- **`[44, 12, 15]_2`** (`lcd2_44_12_15`): $A_{0} = 1$, $A_{15} = 60$, $A_{16} = 153$, $A_{17} = 200$, $A_{18} = 244$, $A_{19} = 319$, $A_{20} = 379$, $A_{21} = 419$, $A_{22} = 457$, $A_{23} = 482$, $A_{24} = 439$, $A_{25} = 347$, $A_{26} = 267$, $A_{27} = 152$, $A_{28} = 77$, $A_{29} = 57$, $A_{30} = 23$, $A_{31} = 10$, $A_{32} = 7$, $A_{33} = 1$, $A_{34} = 1$, $A_{35} = 1$.
- **`[45, 8, 19]_2`** (`lcd2_45_8_19`): $A_{0} = 1$, $A_{19} = 25$, $A_{20} = 42$, $A_{21} = 50$, $A_{22} = 46$, $A_{23} = 23$, $A_{24} = 15$, $A_{25} = 8$, $A_{26} = 8$, $A_{27} = 11$, $A_{28} = 12$, $A_{29} = 6$, $A_{30} = 2$, $A_{31} = 5$, $A_{32} = 2$.
- **`[45, 10, 17]_2`** (`lcd2_45_10_17`): $A_{0} = 1$, $A_{17} = 42$, $A_{18} = 87$, $A_{19} = 95$, $A_{20} = 93$, $A_{21} = 98$, $A_{22} = 101$, $A_{23} = 108$, $A_{24} = 113$, $A_{25} = 91$, $A_{26} = 73$, $A_{27} = 47$, $A_{28} = 31$, $A_{29} = 24$, $A_{30} = 11$, $A_{31} = 6$, $A_{32} = 2$, $A_{33} = 1$.
- **`[46, 8, 20]_2`** (`lcd2_46_8_20`): $A_{0} = 1$, $A_{20} = 74$, $A_{22} = 80$, $A_{24} = 42$, $A_{26} = 29$, $A_{28} = 14$, $A_{30} = 10$, $A_{32} = 5$, $A_{34} = 1$.
- **`[46, 10, 18]_2`** (`lcd2_46_10_18`): $A_{0} = 1$, $A_{18} = 122$, $A_{20} = 200$, $A_{22} = 208$, $A_{24} = 201$, $A_{26} = 159$, $A_{28} = 90$, $A_{30} = 38$, $A_{32} = 4$, $A_{34} = 1$.
- **`[47, 7, 21]_2`** (`lcd2_47_7_21`): $A_{0} = 1$, $A_{21} = 23$, $A_{22} = 31$, $A_{23} = 23$, $A_{24} = 19$, $A_{25} = 10$, $A_{26} = 3$, $A_{27} = 1$, $A_{28} = 7$, $A_{29} = 2$, $A_{30} = 2$, $A_{31} = 4$, $A_{32} = 1$, $A_{33} = 1$.
- **`[47, 8, 20]_2`** (`lcd2_47_8_20`): $A_{0} = 1$, $A_{20} = 62$, $A_{22} = 66$, $A_{24} = 46$, $A_{26} = 45$, $A_{28} = 22$, $A_{30} = 8$, $A_{32} = 5$, $A_{34} = 1$.
- **`[47, 9, 19]_2`** (`lcd2_47_9_19`): $A_{0} = 1$, $A_{19} = 45$, $A_{20} = 57$, $A_{21} = 54$, $A_{22} = 76$, $A_{23} = 53$, $A_{24} = 49$, $A_{25} = 43$, $A_{26} = 29$, $A_{27} = 31$, $A_{28} = 27$, $A_{29} = 20$, $A_{30} = 14$, $A_{31} = 7$, $A_{32} = 2$, $A_{33} = 3$, $A_{34} = 1$.
- **`[48, 9, 19]_2`** (`lcd2_48_9_19`): $A_{0} = 1$, $A_{19} = 27$, $A_{20} = 56$, $A_{21} = 58$, $A_{22} = 57$, $A_{23} = 48$, $A_{24} = 39$, $A_{25} = 52$, $A_{26} = 51$, $A_{27} = 39$, $A_{28} = 34$, $A_{29} = 22$, $A_{30} = 11$, $A_{31} = 6$, $A_{32} = 6$, $A_{33} = 4$, $A_{34} = 1$.
- **`[49, 7, 22]_2`** (`lcd2_49_7_22`): $A_{0} = 1$, $A_{22} = 24$, $A_{23} = 29$, $A_{24} = 24$, $A_{25} = 21$, $A_{26} = 3$, $A_{27} = 7$, $A_{28} = 7$, $A_{29} = 3$, $A_{30} = 1$, $A_{32} = 4$, $A_{33} = 4$.
- **`[49, 8, 21]_2`** (`lcd2_49_8_21`): $A_{0} = 1$, $A_{21} = 29$, $A_{22} = 47$, $A_{23} = 45$, $A_{24} = 38$, $A_{25} = 23$, $A_{26} = 14$, $A_{27} = 11$, $A_{28} = 12$, $A_{29} = 7$, $A_{30} = 11$, $A_{31} = 7$, $A_{32} = 5$, $A_{33} = 5$, $A_{35} = 1$.
- **`[49, 9, 20]_2`** (`lcd2_49_9_20`): $A_{0} = 1$, $A_{20} = 44$, $A_{21} = 61$, $A_{22} = 71$, $A_{23} = 56$, $A_{24} = 55$, $A_{25} = 37$, $A_{26} = 35$, $A_{27} = 53$, $A_{28} = 26$, $A_{29} = 31$, $A_{30} = 13$, $A_{31} = 10$, $A_{32} = 10$, $A_{33} = 7$, $A_{34} = 1$, $A_{35} = 1$.
- **`[49, 10, 19]_2`** (`lcd2_49_10_19`): $A_{0} = 1$, $A_{19} = 48$, $A_{20} = 93$, $A_{21} = 90$, $A_{22} = 103$, $A_{23} = 105$, $A_{24} = 84$, $A_{25} = 108$, $A_{26} = 96$, $A_{27} = 71$, $A_{28} = 85$, $A_{29} = 50$, $A_{30} = 39$, $A_{31} = 31$, $A_{32} = 9$, $A_{33} = 8$, $A_{34} = 2$, $A_{35} = 1$.
- **`[50, 8, 22]_2`** (`lcd2_50_8_22`): $A_{0} = 1$, $A_{22} = 76$, $A_{24} = 81$, $A_{26} = 41$, $A_{28} = 23$, $A_{30} = 14$, $A_{32} = 14$, $A_{34} = 5$, $A_{36} = 1$.
- **`[50, 9, 20]_2`** (`lcd2_50_9_20`): $A_{0} = 1$, $A_{20} = 34$, $A_{21} = 50$, $A_{22} = 50$, $A_{23} = 65$, $A_{24} = 42$, $A_{25} = 53$, $A_{26} = 55$, $A_{27} = 43$, $A_{28} = 34$, $A_{29} = 24$, $A_{30} = 28$, $A_{31} = 11$, $A_{32} = 9$, $A_{33} = 9$, $A_{34} = 3$, $A_{35} = 1$.
- **`[50, 10, 20]_2`** (`lcd2_50_10_20`): $A_{0} = 1$, $A_{20} = 142$, $A_{22} = 189$, $A_{24} = 197$, $A_{26} = 196$, $A_{28} = 154$, $A_{30} = 101$, $A_{32} = 32$, $A_{34} = 10$, $A_{36} = 2$.
- **`[24, 9, 10]_3`** (`lcd3_24_9_10`): $A_{0} = 1$, $A_{10} = 216$, $A_{11} = 408$, $A_{12} = 816$, $A_{13} = 1274$, $A_{14} = 2194$, $A_{15} = 3066$, $A_{16} = 3348$, $A_{17} = 3252$, $A_{18} = 2354$, $A_{19} = 1578$, $A_{20} = 780$, $A_{21} = 318$, $A_{22} = 64$, $A_{23} = 8$, $A_{24} = 6$.
- **`[24, 10, 9]_3`** (`lcd3_24_10_9`): $A_{0} = 1$, $A_{9} = 170$, $A_{10} = 492$, $A_{11} = 1102$, $A_{12} = 2334$, $A_{13} = 4088$, $A_{14} = 6692$, $A_{15} = 8916$, $A_{16} = 10308$, $A_{17} = 9582$, $A_{18} = 7182$, $A_{19} = 4626$, $A_{20} = 2360$, $A_{21} = 912$, $A_{22} = 250$, $A_{23} = 28$, $A_{24} = 6$.

---

## Independent Verification

### 1. Zero-Dependency Python 3 Exhaustive Verifier

```bash
python3 verify_lcd_wave3.py
```

The verifier requires only the Python 3 standard library and checks:
1. Exact SHA-256 checksums, dimensions, field symbols, systematic form $G = [I_k \mid A]$, and zero zero-columns for every matrix in [`codes/`](codes/).
2. Full generator rank $\operatorname{rank}(G) = k$ and Massey's LCD criterion $\operatorname{rank}(G G^T) = k$, $\det(G G^T) \neq 0 \pmod q$.
3. Exhaustive enumeration over all $q^k$ codewords confirming exact $d$, $A_d$, even-code parity (where applicable), and complete weight enumerator against [`codes/index.json`](codes/index.json).
4. Negative mutation controls confirming that both a single-entry perturbation and a singular-Gram self-orthogonal control matrix are rejected.

### 2. Independent Magma Verification Script

```bash
magma codes/verify_magma.m
```

### 3. Checksum Verification

```bash
sha256sum -c SHA256SUMS
```

---

## References

1. J. L. Massey, *Linear codes with complementary duals*, Discrete Mathematics, 106/107:337–342, 1992.
2. C. Carlet and S. Guilley, *Complementary dual codes for counter-measures to side-channel attacks*, Advances in Mathematics of Communications, 10(1):131–150, 2016.
3. C. Carlet, S. Mesnager, C. Tang, Y. Qi, and R. Pellikaan, *Linear codes over $\mathbb{F}_q$ are equivalent to LCD codes for $q > 3$*, IEEE Transactions on Information Theory, 64(4):3010–3017, 2018.
4. K. Guenda, S. Jitman, and T. A. Gulliver, *Constructions of good entanglement-assisted quantum error correcting codes*, Designs, Codes and Cryptography, 86(1):121–136, 2018.
5. M. Araya, M. Harada, and K. Saito, *On the minimum weights of binary LCD codes and ternary LCD codes*, Finite Fields and Their Applications, 76:101925, 2021 (arXiv:1908.08661).
6. S. Bouyuklieva, *Optimal binary LCD codes*, Designs, Codes and Cryptography, 89(11):2445–2461, 2021 (arXiv:2010.13399).
7. K. Ishizuka and K. Saito, *Construction for both self-dual codes and LCD codes*, Advances in Mathematics of Communications, 17(1):139–151, 2023.
8. S. Li, M. Shi, and H. Liu, *Several constructions of optimal LCD codes over small finite fields*, Cryptography and Communications, 16(4):779–800, 2024 (arXiv:2206.04936; code database: `https://ahu-coding.github.io/code1/`).
9. G. Wang, S. Liu, and H. Liu, *New constructions of optimal binary LCD codes*, Finite Fields and Their Applications, 95:102381, 2024 (arXiv:2302.00906; Table 6).
10. E. Karabakla, *Extended LP bound for LCD codes and new binary and ternary LCD codes*, M.Sc. Thesis, Middle East Technical University, July 2025 (`https://github.com/karabakla/code_search`).
11. J. An, J.-H. Hong, J.-L. Kim, and H. Lim, *Shortest LCD embeddings of binary, ternary and quaternary linear codes*, arXiv:2601.20600, 2026.
12. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, `https://www.codetables.de/` (accessed December 2026).

---

## License

MIT License. See [`LICENSE`](LICENSE).
