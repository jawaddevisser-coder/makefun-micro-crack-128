# Local checks

Machine: shared-CPU VM, Python 3.12.3 locally (the grader runs
Python 3.13). Times are wall clock for the whole process, startup
included, best of 9 runs; the per-test cap is 750 ms.

## Public examples (exact byte match with reference)

- ex1-brief: OK, 41.7 ms
- ex2-edges: OK, 82.8 ms
- p1-practice: OK, 81.4 ms
- p2-full: OK, 74.1 ms

## Kit grader

`grade-local --worktree --driver process` (no Docker and no
python3.13 on this machine, so the process driver ran with a
python3.12 binary named python3.13 on PATH; this validates the
/input -> /output contract via MAKEFUN_INPUT_DIR/MAKEFUN_OUTPUT_DIR,
not the pinned image): 100 of 100 points, 4 of 4 cases passed,
L1 regrade reproduced byte for byte.

## Correctness beyond the examples

- Brute-force comparison for every n in 2..4999: no mismatches.
- 300 uniform random values in [2, 2^62): factor product equals the
  input and factors are sorted, every time.
- Edge values checked by hand: 2^61, 3^39, 999999937^2, 2047 and
  3215031751 (strong pseudoprimes), 561 (Carmichael),
  3825123056546413051 (strong pseudoprime to the first nine prime
  bases — factored correctly by the Sinclair base set),
  2^62 - 1 = 3 * 715827883 * 2147483647, largest prime below 2^62,
  2^62 - 2.

## Synthetic mixes (in-process, 128 numbers unless noted)

- 128 primes of 30..62 bits: 7.6 ms
- 128 smooth numbers: 1.0 ms
- 128 products of three primes (16/18/20 bits): 59.2 ms
- 5 hard semiprimes (31-bit x 30-bit primes): 64.7 ms
- One hard semiprime (two primes near 2^31): about 13-17 ms,
  roughly 50k Brent steps at ~0.33 microseconds per step
