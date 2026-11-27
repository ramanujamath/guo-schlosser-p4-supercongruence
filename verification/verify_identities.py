"""Check the two exact identities of Section 3 and every intermediate
congruence of Sections 4-5, for primes p = 3 (mod 7) with p > 3.

For each prime p = 7h + 3 we set N = 5h + 2 = (5p - 1)/7 and verify, in exact
rational arithmetic:

  * the specialisation of Lemma 2.1 with the parameters (3.3) / (3.5)
    literally equals sum_k T_k R_U(k) for U0 and U1 (so the bookkeeping of
    which factors cancel is right);
  * the identities  sum_{k=0}^N T_k R_{U0}(k) = 0  and  sum T_k R_{U1}(k) = 0;
  * the expansions  R_U(k) = 1 - (C2/2) p^2 D_k + (C3/3) p^3 E_k (mod p^4);
  * S_N = 35 p^2 H_D,  S_N = 15 p^2 H_D + 40 p^3 H_E   (mod p^4);
  * H_D = 2 p H_E (mod p^2),  S_N = 70 p^3 H_E (mod p^4);
  * the reflection laws T_{N-k} = -T_k and E_{N-k} = E_k (mod p),
    T_{N/2} = 0 (mod p), and H_E = 0 (mod p);
  * every T_k with N < k <= p-1 is divisible by p^7.

Usage:  python3 verify_identities.py [LIMIT]     (default LIMIT = 200)
"""

import sys
from fractions import Fraction

from common import poch, primes_3_mod_7, term, vp, vp_at_least

ALPHA = Fraction(1, 7)


def lemma_term(k, N, ns, betas):
    t = (ALPHA + 2 * k) / ALPHA
    t *= poch(ALPHA, k) * poch(Fraction(-N), k)
    t /= poch(Fraction(1), k) * poch(ALPHA + N + 1, k)
    for n, b in zip(ns, betas):
        t *= poch(b, k) * poch(ALPHA + n + 1 - b, k)
        t /= poch(ALPHA + 1 - b, k) * poch(b - n, k)
    return t


def R(U, k, p):
    out = Fraction(1)
    for u in U:
        for j in range(k):
            out *= (1 + Fraction(u * p, 7 * j + 1)) / (1 - Fraction(u * p, 7 * j + 7))
    return out


def D(k):
    return sum((Fraction(1, (7 * j + 1) ** 2) - Fraction(1, (7 * j + 7) ** 2) for j in range(k)), Fraction(0))


def E(k):
    return sum((Fraction(1, (7 * j + 1) ** 3) + Fraction(1, (7 * j + 7) ** 3) for j in range(k)), Fraction(0))


def check_prime(p):
    h = (p - 3) // 7
    N = 5 * h + 2
    assert 7 * N + 1 == 5 * p and 14 * N + 2 == 10 * p
    assert h % 2 == 0 and N % 2 == 0
    ns = (2 * h, 2 * h, h)
    assert sum(ns) == N - 2

    U0 = (1, -1, 3, -3, 5, -5)
    U1 = (1, 1, 1, 1, 1, -5)
    beta0 = (Fraction(1 - 3 * p, 7), Fraction(1 - p, 7), Fraction(4, 7))
    beta1 = (Fraction(1 + p, 7), Fraction(1 + p, 7), Fraction(4, 7))

    T = [term(k) for k in range(p)]
    Dk = [D(k) for k in range(N + 1)]
    Ek = [E(k) for k in range(N + 1)]

    for U, betas in ((U0, beta0), (U1, beta1)):
        C1 = sum(U)
        C2 = sum(u * u for u in U)
        C3 = sum(u ** 3 for u in U)
        assert C1 == 0
        total = Fraction(0)
        for k in range(N + 1):
            r = R(U, k, p)
            # The lemma's summand equals T_k R_U(k) exactly.
            assert lemma_term(k, N, ns, betas) == T[k] * r, (p, U, k)
            # Expansion modulo p^4.
            approx = 1 - Fraction(C2, 2) * p ** 2 * Dk[k] + Fraction(C3, 3) * p ** 3 * Ek[k]
            assert vp_at_least(r - approx, p, 4), (p, U, k)
            total += T[k] * r
        assert total == 0, (p, U)
    # (C2, C3) values used in the text.
    assert (sum(u * u for u in U0), sum(u ** 3 for u in U0)) == (70, 0)
    assert (sum(u * u for u in U1), sum(u ** 3 for u in U1)) == (30, -120)

    S = sum(T[: N + 1], Fraction(0))
    HD = sum((T[k] * Dk[k] for k in range(N + 1)), Fraction(0))
    HE = sum((T[k] * Ek[k] for k in range(N + 1)), Fraction(0))
    assert vp_at_least(S - 35 * p ** 2 * HD, p, 4)
    assert vp_at_least(S - 15 * p ** 2 * HD - 40 * p ** 3 * HE, p, 4)
    assert vp_at_least(HD - 2 * p * HE, p, 2)
    assert vp_at_least(S - 70 * p ** 3 * HE, p, 4)

    for k in range(N + 1):
        assert vp_at_least(T[N - k] + T[k], p, 1), (p, k)
        assert vp_at_least(Ek[N - k] - Ek[k], p, 1), (p, k)
    assert vp(T[N // 2], p) >= 1
    assert vp_at_least(HE, p, 1)

    for k in range(N + 1, p):
        assert vp(T[k], p) >= 7, (p, k)
    for k in range(N + 1):
        assert vp(T[k], p) >= 0
    return N


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    ps = [p for p in primes_3_mod_7(limit) if p > 3]
    for p in ps:
        N = check_prime(p)
        print(f"p = {p:4d}  N = {N:4d}  all identities and intermediate congruences hold")
    print(f"Checked {len(ps)} primes p = 3 (mod 7), 3 < p <= {limit}.")


if __name__ == "__main__":
    main()
