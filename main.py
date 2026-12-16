"""Crack 128 Big Numbers: fastest exact Python factorer.

Reads one case from /input/<id>.in, writes prime factors (one line per
number, non-decreasing, with multiplicity) to /output/<id>.out.
Every X is below 2**62.  Standard library only.

Method: strip factors of two by bit tricks, strip odd prime factors up
to 1000 with one gcd against their primorial (then locate them chunk by
chunk), prove primality with deterministic Miller-Rabin base sets sized
to the remainder, catch prime squares with isqrt, and split the rest
with Brent's Pollard rho using batched gcd.  Duplicates are cached.
"""

import os
import sys
from math import gcd, isqrt, prod


def _odd_primes(limit=1000):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = b"\x00" * len(bs[i * i::i])
    return [i for i in range(3, limit + 1, 2) if bs[i]]


_PRIMES = _odd_primes()
PRIMORIAL = prod(_PRIMES)
# (chunk product, chunk primes) groups, ascending, for locating the
# small factors a primorial gcd found without scanning every prime.
CHUNKS = tuple(
    (prod(_PRIMES[i:i + 21]), tuple(_PRIMES[i:i + 21]))
    for i in range(0, len(_PRIMES), 21)
)

# Deterministic Miller-Rabin bases by size tier; the last set is
# Sinclair's, exact for every n < 2**64.
BASES_SMALL = (2, 7, 61)                    # n < 4,759,123,141
BASES_MID = (2, 3, 5, 7, 11)               # n < 2,152,302,898,747
BASES_BIG = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Exact primality for odd n > 1000 with no factor <= 1000."""
    if n < 4759123141:
        bases = BASES_SMALL
    elif n < 2152302898747:
        bases = BASES_MID
    else:
        bases = BASES_BIG
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def rho(n):
    """Return a nontrivial factor of composite odd n (Brent's rho)."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                m = r - k
                if m > 128:
                    m = 128
                # Two differences per modular reduction of q: the
                # product stays under 2**186, still a cheap multiply.
                for _ in range(m // 2):
                    y = (y * y + c) % n
                    d = x - y
                    y = (y * y + c) % n
                    q = q * d * (x - y) % n
                if m % 2:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def split(n, out):
    """Append prime factors of n (no factor <= 1000) to out."""
    if n == 1:
        return
    if n < 1018081 or is_prime(n):  # below 1009**2 it must be prime
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        split(r, out)
        split(r, out)
        return
    d = rho(n)
    split(d, out)
    split(n // d, out)


def factor_line(x):
    out = []
    n = x
    v = (n & -n).bit_length() - 1
    if v:
        out.extend([2] * v)
        n >>= v
    if n > 1:
        g = gcd(n, PRIMORIAL)
        if g > 1:
            for chunk_prod, chunk in CHUNKS:
                if g == 1:
                    break
                if gcd(g, chunk_prod) > 1:
                    for p in chunk:
                        if g % p == 0:
                            while n % p == 0:
                                out.append(p)
                                n //= p
                            g //= p
                            if g == 1:
                                break
        if n > 1:
            split(n, out)
            out.sort()
    return " ".join(map(str, out))


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    cache = {}
    lines = []
    for x in nums[1:1 + nums[0]]:
        line = cache.get(x)
        if line is None:
            line = factor_line(x)
            cache[x] = line
        lines.append(line)
    return "\n".join(lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = None
    if names:
        name = names[0]
        with open(in_dir + "/" + name, "rb") as f:
            data = f.read()
        out = solve(data)
        if name.endswith(".in"):
            name = name[:-3]
        with open(out_dir + "/" + name + ".out", "w") as f:
            f.write(out)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
