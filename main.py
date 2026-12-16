import os
from math import gcd, isqrt, prod

PRIMES = [i for i in range(2, 1000) if all(i % p for p in range(2, isqrt(i) + 1))]
PRIMORIAL = prod(PRIMES)


def is_prime(n):
    if n < 2:
        return False
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    g_ = gcd
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            i = r
            while i:
                y = (y * y + c) % n
                i -= 1
            k = 0
            while k < r and g == 1:
                ys = y
                i = min(128, r - k)
                while i:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i -= 1
                g = g_(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = g_(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def factor(n, f):
    if n == 1:
        return
    if is_prime(n):
        f[n] = f.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, f)
        factor(r, f)
        return
    d = rho(n)
    factor(d, f)
    factor(n // d, f)


def sigma(n):
    f = {}
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if g % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                f[p] = e
                g //= p
                if g == 1:
                    break
    factor(n, f)
    s = 1
    for p, e in f.items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(x for x in os.listdir(idir) if x.endswith(".in"))
    with open(os.path.join(idir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    cache = {}
    out = []
    for x in nums[1:1 + nums[0]]:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(str(v))
    with open(os.path.join(odir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
