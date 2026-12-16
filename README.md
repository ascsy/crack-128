# crack-128

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/ascsy/crack-128/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/ascsy/crack-128/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast exact factorization of up to 128 integers below 2^62 in Python. Factors of 2 come from the trailing-zero count, one gcd against the primorial of the odd primes under 1000 reveals every small prime factor at once, deterministic Miller-Rabin below 2^64 judges primality (strong pseudoprimes included), and Pollard-Brent rho with batched gcd splits the remaining composites after an exact square check. Reads `/input/<id>.in`, writes prime factors in non-decreasing order to `/output/<id>.out`.

## Run it

```sh
python3 main.py
```

Verified against the kit's four public examples, every integer from 2 to 4999, known strong pseudoprimes and Carmichael numbers, prime powers, and a 128-number stress batch of hard semiprimes and 62-bit primes.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
