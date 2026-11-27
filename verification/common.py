"""Shared helpers for the verification scripts.

All arithmetic is exact (Python integers and fractions.Fraction); nothing
here uses floating point.
"""

from fractions import Fraction


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_3_mod_7(limit: int):
    """Primes p <= limit with p = 3 (mod 7)."""
    return [p for p in range(3, limit + 1) if p % 7 == 3 and is_prime(p)]


def poch(a: Fraction, k: int) -> Fraction:
    """Rising factorial (a)_k = a (a+1) ... (a+k-1)."""
    out = Fraction(1)
    for j in range(k):
        out *= a + j
    return out


def vp(x: Fraction, p: int) -> int:
    """p-adic valuation of a nonzero rational number."""
    if x == 0:
        raise ValueError("valuation of 0 is infinite")
    num, den = x.numerator, x.denominator
    v = 0
    while num % p == 0:
        num //= p
        v += 1
    while den % p == 0:
        den //= p
        v -= 1
    return v


def vp_at_least(x: Fraction, p: int, e: int) -> bool:
    """True if x = 0 or v_p(x) >= e, i.e. x = 0 (mod p^e) in Z_p."""
    return x == 0 or vp(x, p) >= e


def term(k: int) -> Fraction:
    """T_k = (14k+1) * ((1/7)_k / k!)^7."""
    a = poch(Fraction(1, 7), k) / poch(Fraction(1), k)
    return (14 * k + 1) * a ** 7
