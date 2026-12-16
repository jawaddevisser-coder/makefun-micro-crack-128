# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/jawaddevisser-coder/makefun-micro-crack-128/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/jawaddevisser-coder/makefun-micro-crack-128/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for [Crack 128 Big Numbers: Fastest Python Factorer](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) (closes 19 Dec 2026 08:00 WIB).

## What it is

A Python 3.13 standard-library-only exact factorer for up to 128
integers below 2^62. `main.py` reads one case from `/input/<id>.in`
(or `$MAKEFUN_INPUT_DIR`) and writes each number's prime factors, in
non-decreasing order with multiplicity, one line per number, to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

## How it is fast

- Factors of two are stripped with one bit trick, not a loop.
- Odd prime factors up to 1000 are found with a single gcd against
  their primorial, then located chunk by chunk — no 168-step trial
  division, and composites with a small factor never reach
  Miller-Rabin or Pollard rho.
- Primality is exact: deterministic Miller-Rabin base sets sized to
  the remainder (3 bases below 4.76e9, 5 below 2.16e12, Sinclair's
  7-base set exact below 2^64 above that), so strong pseudoprimes and
  Carmichael numbers are judged correctly.
- Prime squares are caught instantly with `isqrt` instead of a long
  rho run; remainders below 1009^2 are prime by the trial bound.
- The rest is split by Brent's Pollard rho with batched gcd (one gcd
  per 128 steps, two differences per modular reduction of the batch
  product), seeded deterministically so both graded runs agree.
- Duplicate inputs are answered from a cache.

See [STRATEGY.md](STRATEGY.md) for the full design and
[CHECK.md](CHECK.md) for local test results.
