# Crack 128 Big Numbers: fastest Python factorer entry.
# Reads /input/<id>.in (line 1: N, then N integers X, 2 <= X <= 2^62-1)
# and writes /output/<id>.out with each X's prime factors in
# non-decreasing order, one line per X.
#
# Approach:
#  - factors of 2 come from the trailing-zero count;
#  - a single gcd with the primorial of the odd primes under 1000
#    reveals every small prime factor at once, and only then is the
#    prime list walked to pull those factors out;
#  - deterministic Miller-Rabin below 2^64 (Sinclair's seven bases,
#    with smaller proven sets for smaller inputs) so the strong
#    pseudoprimes in the tests are still caught;
#  - Pollard-Brent rho with batched gcd for what remains composite,
#    after an exact square check for prime squares.
import os
import sys
from math import gcd, isqrt


def _odd_primes(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start::step] = b"\x00" * ((limit - 1 - start) // step + 1)
    return [i for i in range(3, limit, 2) if sieve[i]]


_PRIMES = _odd_primes(1000)
_PRIMORIAL = 1
for _p in _PRIMES:
    _PRIMORIAL *= _p

# Proven deterministic strong-test bases by size.
_BASES_HUGE = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # < 2^64
_BASES_MID = (2, 3, 5, 7, 11)   # < 2,152,302,898,747
_BASES_LOW = (2, 7, 61)          # < 4,759,123,141


def is_prime(n):
    if n < 4759123141:
        bases = _BASES_LOW
    elif n < 2152302898747:
        bases = _BASES_MID
    else:
        bases = _BASES_HUGE
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _brent(n):
    """A nontrivial factor of composite n, Pollard-Brent style."""
    if n % 3 == 0:
        return 3
    y, c, batch = 2, 1, 128
    g = r = q = 1
    ys = y
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(batch if batch < r - k else r - k):
                y = (y * y + c) % n
                q = q * (x - y) % n
            g = gcd(q, n)
            k += batch
        r <<= 1
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(x - ys, n)
    return g


def _split(n, out):
    """Append the prime factors of odd n with no factor under 1000."""
    if n == 1:
        return
    if n < 1000000 or is_prime(n):
        out.append(n)
        return
    root = isqrt(n)
    if root * root == n:
        _split(root, out)
        _split(root, out)
        return
    d = _brent(n)
    _split(d, out)
    _split(n // d, out)


def factor(n):
    out = []
    twos = (n & -n).bit_length() - 1
    if twos:
        out.extend([2] * twos)
        n >>= twos
    if n > 1:
        g = gcd(n, _PRIMORIAL)
        if g > 1:
            for p in _PRIMES:
                if p * p > g:
                    break
                if g % p == 0:
                    while n % p == 0:
                        out.append(p)
                        n //= p
                    while g % p == 0:
                        g //= p
                    if g == 1:
                        break
            if g > 1:
                # Every prime up to sqrt(g) was checked, so g is prime.
                while n % g == 0:
                    out.append(g)
                    n //= g
        if n > 1:
            _split(n, out)
    out.sort()
    return out


def main():
    if len(sys.argv) > 2:  # local testing; grading passes no arguments
        in_path, out_path = sys.argv[1], sys.argv[2]
    elif os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        in_path = "/input/" + name
        out_path = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    else:
        in_path = out_path = None
    if in_path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, "rb") as f:
            data = f.read()
    nums = list(map(int, data.split()))
    count = nums[0] if nums else 0
    lines = [" ".join(map(str, factor(x))) for x in nums[1:1 + count]]
    text = "\n".join(lines) + ("\n" if lines else "")
    if out_path is None:
        sys.stdout.write(text)
    else:
        with open(out_path, "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()
