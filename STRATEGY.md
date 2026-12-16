# Strategy

## Problem shape

Up to 128 integers, each 2 <= X <= 2^62 - 1, factored exactly under a
0.75 s wall cap per test, Python startup included; among entries that
pass every hidden test, least CPU time wins. The hidden mixes are
mostly primes, smooth numbers, small-times-large products, products
of three or four mid-sized primes, prime powers, pseudoprimes, and
uniform draws — with only a few hardest semiprimes (both factors
above 2^28) per test, because a plain Brent rho needs tens of
thousands of steps on each of those.

## Where the time goes

- A large prime costs one deterministic Miller-Rabin proof: 7 modular
  exponentiations of 62-bit numbers. That is the floor for the
  mostly-primes test, so the base set is tiered by size — 3 bases
  below 4,759,123,141, 5 below 2,152,302,898,747, and Sinclair's
  7-base set (exact below 2^64) only for the largest remainders.
  Weak base sets are not an option: the hidden tests include the
  published smallest strong pseudoprimes to small base sets.
- A composite whose smallest factor is at most 1000 should never pay
  for Miller-Rabin or rho. One gcd against the primorial of the odd
  primes up to 1000 (about 1.2 microseconds locally) decides whether
  any such factor exists; chunk products then locate which primes
  divide, scanning at most one 21-prime chunk per distinct small
  factor. Plain trial division by all 168 primes costs several times
  more, and extending the primorial to 10000 makes the gcd itself
  about 10 microseconds — measured, and not worth it, since rho
  finds a factor of 1000..10000 in 32..100 steps anyway. A Bernstein
  batch gcd over all 128 numbers was also measured (0.53 ms per test
  for the primorial to 10000, 3.94 ms to 100000) and rejected: the
  saving on the few numbers it helps is smaller.
- Factors of two come out with `(n & -n).bit_length() - 1`, so 2^61
  and friends are O(1).
- A prime square near 2^62 would take rho ~50k steps; `isqrt`
  catches every perfect square in one C call before rho starts.
  After trial division to 1000, any remainder below 1009^2 is prime
  outright.
- What is left for rho is the genuinely hard core: semiprimes and
  products whose smallest factor is large. Brent's cycle search with
  batched gcd (batch 128) runs at about 0.33 microseconds per step
  locally. Variants measured and rejected: accumulating the batch
  product without modular reduction (big-integer multiplies grow
  slower than the saved reductions), batches of 32/64/256 (no gain),
  `pow(y, 2, n)` for the iteration (slower than `y*y % n`). Kept:
  two differences per modular reduction of the batch product, worth
  a few percent. The polynomial seed sequence is deterministic
  (c = 1, 2, ...), so both graded runs produce identical bytes.
- Duplicate X values are factored once and cached by value.

## Exactness

Every path is exact: trial division is complete to 1000, the
Miller-Rabin tiers are proven deterministic for their ranges
(Sinclair's set below 2^64 covers the whole input range), `isqrt`
squares are verified by multiplication, and rho only ever returns a
divisor it found by gcd, with recursion on both parts. Output lines
are sorted non-decreasing with multiplicity, single spaces, one line
per input in input order.
