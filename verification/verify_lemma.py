"""Check Lemma 2.1 (the terminating summation) in exact rational arithmetic.

For integers N, n_1, ..., n_m with N > n_1 + ... + n_m, and parameters
alpha, beta_1, ..., beta_m for which no denominator vanishes,

  sum_{k=0}^N (alpha+2k)/alpha * (alpha)_k (-N)_k / (k! (alpha+N+1)_k)
      * prod_i (beta_i)_k (alpha+n_i+1-beta_i)_k / ((alpha+1-beta_i)_k (beta_i-n_i)_k)
  = 0.

The script tests many random rational parameter choices, and also confirms
that the sum is generally NONZERO when N = n_1 + ... + n_m, so the
hypothesis N > n_1 + ... + n_m cannot simply be dropped.
"""

import itertools
import random
from fractions import Fraction

from common import poch


def lemma_sum(alpha, N, ns, betas):
    total = Fraction(0)
    for k in range(N + 1):
        t = (alpha + 2 * k) / alpha
        t *= poch(alpha, k) * poch(Fraction(-N), k)
        t /= poch(Fraction(1), k) * poch(alpha + N + 1, k)
        for n, b in zip(ns, betas):
            num = poch(b, k) * poch(alpha + n + 1 - b, k)
            den = poch(alpha + 1 - b, k) * poch(b - n, k)
            if den == 0:
                return None
            t *= num / den
        total += t
    return total


def rand_frac(rng):
    return Fraction(rng.randint(-60, 60), rng.randint(1, 13))


def main():
    rng = random.Random(20261127)
    tested = 0
    for m in (1, 2, 3, 4):
        for ns in itertools.product(range(0, 3), repeat=m):
            nu = sum(ns)
            for N in range(nu + 1, nu + 4):
                for _ in range(4):
                    alpha = rand_frac(rng)
                    if alpha == 0 or alpha.denominator == 1:
                        continue
                    betas = [rand_frac(rng) + Fraction(1, 97) for _ in range(m)]
                    s = lemma_sum(alpha, N, ns, betas)
                    if s is None:
                        continue
                    assert s == 0, (alpha, N, ns, betas, s)
                    tested += 1
    print(f"Lemma 2.1: {tested} random exact instances with N > n_1+...+n_m, all sums = 0")

    # Sharpness: N = nu typically gives a nonzero sum.
    nonzero = 0
    trials = 0
    for ns in [(1,), (2,), (1, 1), (2, 1), (1, 1, 1)]:
        N = sum(ns)
        for _ in range(5):
            alpha = Fraction(1, 7) + rng.randint(1, 5)
            betas = [rand_frac(rng) + Fraction(1, 97) for _ in ns]
            s = lemma_sum(alpha, N, ns, betas)
            if s is None:
                continue
            trials += 1
            nonzero += s != 0
    print(f"Boundary case N = n_1+...+n_m: {nonzero}/{trials} instances have a nonzero sum")
    assert nonzero > 0


if __name__ == "__main__":
    main()
