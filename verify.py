"""Integer-only checks for the first-hit and exceptional-index formulas."""


def direct(n):
    numerator = denominator = 1
    for k in range(1, 20 * n + 1):
        numerator *= n + 1
        denominator *= n
        u = numerator // denominator
        v = (numerator * (n + 1)) // (denominator * n)
        if n * v == (n + 1) * u:
            return k
    raise RuntimeError(f"No hit in search window for {n}")


def first_crossing(n):
    def crossed(j):
        return (n + 1)**j >= n**(j + 1)

    lo, hi = 0, 1
    while not crossed(hi):
        lo, hi = hi, hi * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if crossed(mid):
            hi = mid
        else:
            lo = mid
    return hi


def main():
    published = (2, 4, 7, 9, 12, 15, 18, 21, 25, 28, 40, 35, 39)
    misses = []
    for n in range(2, 301):
        k = first_crossing(n)
        u, v = (n + 1)**k, n**k
        assert n * v <= u < (n + 1) * v
        failed = (n + 1) * (u - n * v) >= n * v
        actual = direct(n)
        if n - 2 < len(published):
            assert actual == published[n - 2]
        assert (actual > k) if failed else (actual == k)
        if failed:
            assert (n + 1)**actual >= 2 * n**(actual + 1)
            misses.append((n, k, actual))
    assert [n for n, _, _ in misses] == [12, 108, 266]
    print("A065560 exact checks passed for 2 <= n <= 300.")
    print("(n, first crossing, first hit):", misses)


if __name__ == "__main__":
    main()
