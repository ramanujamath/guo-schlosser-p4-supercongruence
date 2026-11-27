"""Direct check of Theorem 1.1 for many primes, using modular arithmetic.

For each prime p = 3 (mod 7) up to LIMIT this computes

    S(p) = sum_{k=0}^{p-1} (14k+1) ((1/7)_k / k!)^7

in Z/p^PREC Z (tracking powers of p exactly, so no division by p ever
happens), confirms S(p) = 0 (mod p^4), and reports the exact p-adic
valuation of S(p) when it is below PREC.

As a control it also reports v_p(S(p)) for primes in the other residue
classes mod 7, showing that the fourth-power divisibility is special to
p = 3 (mod 7).  The case p = 3 is checked in exact rational arithmetic.

Usage:  python3 verify_theorem.py [LIMIT]     (default LIMIT = 3000)
"""

import sys
from fractions import Fraction

from common import is_prime, term, vp

PREC = 10


def split(n, p):
    """Write the nonzero integer n as p^v * u with p not dividing u."""
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def valuation_of_sum(p, prec=PREC):
    """Return min(v_p(S(p)), prec)."""
    mod = p ** prec
    total = 0
    v_a, u_a = 0, 1  # A_k = (1/7)_k / k! = p^v_a * u_a (u_a a unit mod p^prec)
    inv7 = pow(7, -1, mod)
    for k in range(p):
        if k > 0:
            vn, un = split(7 * (k - 1) + 1, p)  # factor (7(k-1)+1)/7 of (1/7)_k
            vd, ud = split(k, p)                 # factor k of k!  (vd = 0 since k < p)
            v_a += vn - vd
            u_a = u_a * un % mod * inv7 % mod * pow(ud, -1, mod) % mod
        v_t = 7 * v_a
        if v_t >= prec:
            continue
        vc, uc = split(14 * k + 1, p)
        v = v_t + vc
        if v >= prec:
            continue
        total = (total + pow(p, v, mod) * uc * pow(u_a, 7, mod)) % mod
    if total == 0:
        return prec
    v, _ = split(total, p)
    return v


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 3000

    # p = 3: exact computation.
    s3 = sum((term(k) for k in range(3)), Fraction(0))
    print(f"p = 3: S(3) = {s3}, v_3 = {vp(s3, 3)}")
    assert vp(s3, 3) >= 4

    good = []
    for p in range(5, limit + 1):
        if not is_prime(p) or p == 7:
            continue
        v = valuation_of_sum(p)
        if p % 7 == 3:
            assert v >= 4, (p, v)
            good.append((p, v))
    print(f"Primes p = 3 (mod 7), 3 < p <= {limit}: {len(good)} checked, all with v_p(S(p)) >= 4")
    hist = {}
    for _, v in good:
        hist[v] = hist.get(v, 0) + 1
    print("  distribution of v_p(S(p)) (capped at %d): %s" % (PREC, dict(sorted(hist.items()))))
    print("  first few:", ", ".join(f"v_{p}={v}" for p, v in good[:10]))

    print("Control: other residue classes mod 7 (primes 5 < p <= 400)")
    for r in (1, 2, 4, 5, 6):
        vals = [valuation_of_sum(p) for p in range(11, 401) if is_prime(p) and p % 7 == r]
        print(f"  p = {r} (mod 7): min v_p = {min(vals)}, max v_p = {max(vals)} over {len(vals)} primes")


if __name__ == "__main__":
    main()
