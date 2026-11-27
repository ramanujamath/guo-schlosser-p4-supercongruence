# Revision notes

This revision rewrites the original manuscript (`jha_p4_supercongruence.pdf`, 8 pages) after an audit of the mathematics and the citations. The theorem, the method and the structure of the proof are unchanged.

Status key:
- **Done**: fully addressed in the text.
- **Check**: the author should confirm the point. These places are marked `% AUTHOR-CHECK` in the LaTeX source.

## Verdict

The proof is correct. Every step was rechecked by hand. Every explicit identity and congruence was also checked in exact arithmetic for all primes p ≡ 3 (mod 7) with 3 < p < 200, and the theorem itself for all such primes below 3000. No mathematical errors were found. The changes below fix ambiguities, gaps in the justification, and citations.

## Numerical verification

| Claim | Range | Result |
| --- | --- | --- |
| Lemma 2.1 (q → 1 limit of Gasper's summation) | 1060 random exact instances, m ≤ 4 | holds |
| Lemma 2.1 fails if N = n₁+⋯+n_m | 25 instances | nonzero in all 25 |
| Parameter choices give exactly T_k R_{U₀}(k) and T_k R_{U₁}(k) | 17 ≤ p ≤ 199 | exact |
| Σ T_k R_{U₀}(k) = 0, Σ T_k R_{U₁}(k) = 0 | same | exact |
| Lemma 4.1 for U₀, U₁; (4.2), (4.3); H_D ≡ 2pH_E; S_N ≡ 70p³H_E | same | holds |
| T_{N−k} ≡ −T_k, E_{N−k} ≡ E_k, T_{N/2} ≡ 0, H_E ≡ 0 (mod p) | same | holds |
| v_p(T_k) ≥ 7 for N < k ≤ p − 1 | same | holds |
| Theorem 1.1 | p = 3 and all 72 primes 17 ≤ p < 3000 | holds, with v_p = 4 exactly |
| The p = 3 hand computation 1 + 6 + 74 ≡ 0 (mod 81) | — | correct |

## Findings and changes

1. **Ambiguous notation for the summand (Done).** The original typesets the summand so that it reads as (1/7)_{7k}/(k!)⁷, a rising factorial of length 7k. What is meant, and what the q-analogue gives, is the seventh power ((1/7)_k)⁷. The rewrite writes (1/7)_k^7 / k!^7 everywhere and adds A_k = (1/7)_k/k! with T_k = (14k+1)A_k⁷.

2. **The p-adic logarithm step (Done).** The original says that the congruence for log R_U(k) "follows directly" from the Taylor series, and then passes from log R_U(k) back to R_U(k) without comment. Lemma 4.1 now gives the argument. On 1 + pZ_p the logarithm preserves valuation, so it is injective there, and the remainder terms of order four and higher lie in p⁴Z_p because p ≥ 17. This shows R_U(k) ≡ 1 + M (mod p⁴).

3. **Integrality not stated (Done).** The reduction in Section 4 uses T_k ∈ Z_p for k ≤ N, and the original never says this. The rewrite proves it: 7j + 1 is prime to p for j < N, because none of p, 2p, 3p, 4p is ≡ 1 (mod 7).

4. **Parameter bookkeeping (Done).** The original table lists the parameters but does not say which numerator pairs with which denominator. The rewrite adds the identity ((1+up)/7)_k/(1−up/7)_k = A_k r_k(u), lists each pair together with the u it contributes, and shows that no denominator vanishes. The script checks that the specialised summand equals T_k R_U(k) exactly.

5. **The q → 1 specialisation (Done).** The original says only that one "lets q → 1 in the summand". The rewrite explains how [14k+1] and (q;q⁷)_k/(q⁷;q⁷)_k specialise, why the denominators stay prime to Φ_p(q) for k ≤ p − 1, and that the result is a classical case of the conjecture, not the q-conjecture itself.

6. **Citations (Done / Check).**
   - The mod Φ_n(q)³ result for r = 1 was first proved in Guo–Schlosser, *Symmetry* 11 (2019), Art. 268. That paper is now cited. The mod Φ³ result for general r is in *Bull. Aust. Math. Soc.* 105 (2022), and the mod Φ⁴ conjecture is in *RACSAM* 115 (2021), Conjecture 3. These locators were checked against the Bull. Aust. paper. **Check:** the theorem number for the r = 1 result in the *Symmetry* paper.
   - The terminating summation is [GS-Bull, Eq. (2.3)], which comes from Gasper [Fields Inst. Commun. 14, Eq. (5.13)] and Gasper–Rahman Ex. 2.33(i). This matches what GS-Bull itself cites.
   - Gasper (1981, SIAM J. Math. Anal.) appeared in the reference list but was never cited in the text. It is now cited as background.

7. **New remark on sharpness (Done).** Remark 7.1 reports that v_p of the sum is exactly 4 for every prime p ≡ 3 (mod 7) below 3000. For other residue classes mod 7 the valuation is 3, 1 or 0. This supports the view that the theorem is sharp and that the hypothesis p ≡ 3 (mod 7) is needed.

8. **Readability (Done).** The rewrite defines every symbol before use (q-shifted factorial, [m], Φ_n, p-adic unit, congruences in Z_p, C_r(U), H^{(3)}_m). It explains the terms "supercongruence" and "Karlsson–Minton type", adds an outline of the proof, splits the reflection argument into three labelled steps, and states the main reductions as numbered propositions.

9. **Author information (Check).** The address is now "Greater Noida, Uttar Pradesh, India" with the email address. The 1103 manuscript uses "Independent researcher, Greater Noida", and a submission system there lists IIIT Hyderabad. Choose one affiliation and use it in every manuscript.

## Novelty

A literature search did not turn up an earlier proof of this p⁴ congruence, or of the q-analogue modulo Φ_n(q)⁴ for d = 7, r = 1. Guo and Schlosser (2022) describe the q-conjecture as open. The search was not exhaustive, so a MathSciNet or zbMATH check before submission is advisable.
