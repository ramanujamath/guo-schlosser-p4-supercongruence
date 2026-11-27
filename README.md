# A fourth-power supercongruence from a conjecture of Guo and Schlosser

This repository holds the paper *A fourth-power supercongruence arising from a conjecture of Guo and Schlosser* by Sumit Kumar Jha, and the code that checks its results.

## The result

For every prime p ≡ 3 (mod 7),

Σ_{k=0}^{p−1} (14k + 1) (1/7)_k⁷ / (k!)⁷ ≡ 0 (mod p⁴),

where (a)_k = a(a+1)···(a+k−1) is the rising factorial.

This is the classical (q = 1) case d = 7, r = 1, n = p of a family of q-supercongruences of Guo and Schlosser. They proved the family modulo Φ_n(q)³, which gives the congruence above modulo p³, and conjectured that it holds modulo Φ_n(q)⁴.

Numerically, p⁴ is exactly the right modulus: for all 72 primes p ≡ 3 (mod 7) with 3 < p < 3000, the sum is divisible by p⁴ but not by p⁵.

## Method

- **One summation, two specialisations.** Gasper's terminating Karlsson–Minton type summation is specialised in two ways. Each gives an exact identity Σ_{k≤N} T_k R(k) = 0, where N = (5p−1)/7 and R(k) is a correction factor of the form 1 + O(p²).
- **Expansion.** Expanding the correction factors to order p³ gives two congruences modulo p⁴. Eliminating the p² term leaves S_N ≡ 70 p³ H_E (mod p⁴).
- **Symmetry.** Under k ↦ N − k, each term of H_E changes sign modulo p, so H_E ≡ 0 (mod p).
- **Tail.** Every term with N < k ≤ p − 1 is divisible by p⁷. The case p = 3 is checked directly.

## Contents

| Path | What it is |
| --- | --- |
| `paper/main.tex`, `paper/main.pdf` | Revised manuscript |
| `verification/verify_lemma.py` | Lemma 2.1 on about 1000 random exact instances, plus a check that the hypothesis N > n₁+⋯+n_m is needed |
| `verification/verify_identities.py` | Proposition 3.1 (both exact identities, including that the parameter choices produce exactly T_k R_U(k)), Lemma 4.1, (4.2)–(4.3), Propositions 4.2 and 5.1, and the tail bound, for every prime p ≡ 3 (mod 7) up to a limit |
| `verification/verify_theorem.py` | Theorem 1.1 directly for primes up to 3000, the exact p-adic valuation of the sum, the case p = 3, and other residue classes mod 7 as a control |
| `verification/common.py` | Shared exact-arithmetic helpers |
| `REVISION_NOTES.md` | Audit findings and what changed from the original manuscript |

The scripts use plain Python 3 with no dependencies. All arithmetic is exact (integers and `fractions.Fraction`).

## Running

```
cd verification
python3 verify_lemma.py
python3 verify_identities.py 200
python3 verify_theorem.py 3000
```

Each script runs in a few seconds.

To build the paper:

```
cd paper && latexmk -pdf main.tex
```
