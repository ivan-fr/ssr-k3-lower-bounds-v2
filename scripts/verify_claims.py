#!/usr/bin/env python3
"""
Independent numerical, algebraic, and 2-adic verification of every quantitative claim in
`SSR_K3_Lower_Bounds_v2.tex` (using only Python stdlib).
"""
import itertools
import math
import random
from decimal import Decimal, getcontext

getcontext().prec = 100


def Q_crit(s: Decimal) -> Decimal:
    return (
        Decimal(504) * s**5
        - Decimal(1920) * s**4
        + Decimal(2491) * s**3
        - Decimal(1409) * s**2
        + Decimal(344) * s
        - Decimal(28)
    )


def Phi3_1D(s: Decimal) -> Decimal:
    return (
        Decimal(3)
        * (Decimal(2) ** 38)
        * s**7
        * (3 * s - 2)
        * (3 * s - 1) ** 2
        * (2 * s - 1) ** 6
        * (2 - s) ** 3
        * (1 - s) ** 9
    )


def v2(n: int) -> int:
    assert n != 0
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def half_norm(cs):
    roots = [Decimal(c).sqrt() for c in cs]
    prod = Decimal(1)
    for signs in itertools.product([1, -1], repeat=len(cs) - 1):
        val = roots[0] + sum(s * r for s, r in zip(signs, roots[1:]))
        prod *= val
    rounded = int(prod.to_integral_value())
    assert abs(prod - Decimal(rounded)) < Decimal("1e-50"), f"Non-integer half-norm: {prod}"
    return rounded


def main():
    # 1. Exact 1D quintic root s* and Phi3_1D(s*)
    lo, hi = Decimal("0.7809236"), Decimal("0.7809237")
    assert Q_crit(lo) > 0 and Q_crit(hi) < 0
    for _ in range(300):
        mid = (lo + hi) / 2
        if Q_crit(mid) > 0:
            lo = mid
        else:
            hi = mid
    s_star = (lo + hi) / 2
    phi_star = Phi3_1D(s_star)
    assert Decimal("5979.859457") < phi_star < Decimal("5979.859459")
    print(f"[OK] s*        = {str(s_star)[:25]}")
    print(f"[OK] Phi3(s*)  = {str(phi_star)[:25]} (in (5979.83, 5980))")

    # 2. Verify k=3 BFMS / classical half-norm improvement factors
    bfms_k3 = Decimal(6) ** (-31)
    ratio_k3 = (Decimal(1) / Decimal(5981)) / bfms_k3
    ratio_k3_even = (Decimal(65536) / Decimal(5981)) / bfms_k3
    assert ratio_k3 > Decimal("2.21e20")
    assert ratio_k3_even > Decimal("1.45e25")
    print(f"[OK] k=3 Thm 1B / 6^-31 = {float(ratio_k3):.4e} (> 2.21e20)")
    print(f"[OK] k=3 Thm 1C / 6^-31 = {float(ratio_k3_even):.4e} (> 1.45e25)")

    # 3. Verify all-k Table 1 values (k = 2, 3, 4, 5)
    expected_n_exp = {2: (7, 3), 3: (31, 15), 4: (127, 63), 5: (511, 255)}
    for k in [2, 3, 4, 5]:
        M = 2 ** (2 * k - 1) - 1
        Mq = 2 ** (2 * k - 2) - 1
        assert (M, Mq) == expected_n_exp[k]
        # Theorem 2A / half-norm = (2k)^(M/2) / sqrt(e)
        log10_2a = (M / 2) * math.log10(2 * k) - 0.5 * math.log10(math.e)
        # Theorem 2B / half-norm = sqrt(2/e) * (4k)^(M/2)
        log10_2b = (M / 2) * math.log10(4 * k) + 0.5 * math.log10(2 / math.e)
        # Verify exact algebraic identity: 2^(2^(2k-2)) * (2k)^(-(M/2)) / sqrt(e) == sqrt(2/e) * k^(-(M/2))
        lhs = (2 ** (2 * k - 2)) * math.log10(2) - (M / 2) * math.log10(2 * k) - 0.5 * math.log10(math.e)
        rhs = 0.5 * math.log10(2 / math.e) - (M / 2) * math.log10(k)
        assert abs(lhs - rhs) < 1e-12
        print(
            f"[OK] k={k}: generic exp=-{M}/2, subfield exp=-{Mq}/2, "
            f"Thm2A/BFMS=10^{log10_2a:.3f}, Thm2B/BFMS=10^{log10_2b:.3f}"
        )

    # 4. Verify sharpness of Lemma 2.1(2) & Lemma 4.3 (2^(2^(2k-2)) | N_half)
    # k = 2 sharpness: (1, 2) vs (1, 2)? No, (1, 3) vs (2, 2): sum = 8 (even)
    m2_witness = half_norm([1, 2, 1, 4])  # sum = 8
    assert m2_witness != 0 and v2(m2_witness) == 4
    print(f"[OK] k=2 sharpness witness (1,2;1,4): N_half={m2_witness}, v2={v2(m2_witness)} == 2^2 = 4")

    # k = 3 sharpness: (1, 2, 3) vs (1, 1, 2) (sum = 10, even)
    m3_witness = half_norm([1, 2, 3, 1, 1, 2])
    assert m3_witness != 0 and v2(m3_witness) == 16
    print(f"[OK] k=3 sharpness witness (1,2,3;1,1,2): N_half/65536={m3_witness // 65536} (odd!), v2={v2(m3_witness)} == 2^4 = 16")

    # 5. Verify Theorem 3B Vandermonde count for k = 2, 3, 4, 5
    expected_nsmall = {2: 1, 3: 9, 4: 25, 5: 125}
    for k, exp_val in expected_nsmall.items():
        val = math.comb(2 * k, k) // 2 - ((math.comb(k, k // 2) ** 2) // 4 if k % 2 == 0 else 0) - 1
        assert val == exp_val
    print("[OK] Theorem 3B N_small(2..5) = [1, 9, 25, 125]")

    # 6. Randomized check of universal 2-adic divisibility for half-norms (k=2,3) & quarter-norms (k=3)
    rng = random.Random(20261128)
    for k in [2, 3]:
        target_v2 = 2 ** (2 * k - 2)
        min_obs = 10**9
        for _ in range(150):
            cs = [rng.randint(1, 50) for _ in range(2 * k)]
            if sum(cs) % 2 == 1:
                cs[0] += 1
            val = half_norm(cs)
            if val != 0:
                vv = v2(val)
                assert vv >= target_v2, f"Divisibility failed at k={k}, cs={cs}, v2={vv}"
                min_obs = min(min_obs, vv)
        assert min_obs == target_v2
        print(f"[OK] Random even-sum half-norm check k={k}: min v2 = {min_obs} == 2^(2k-2) = {target_v2}")

    # Quarter-norm even-sum check for k=3 (|S|=2 and |S|=4)
    min_q2 = 10**9
    for _ in range(150):
        t = rng.randint(1, 7)
        u, w = rng.randint(1, 4), rng.randint(1, 4)
        c0, s1 = t * u * u, t * w * w
        ys = [rng.randint(1, 30) for _ in range(4)]
        if (c0 + s1 + sum(ys)) % 2 == 1:
            ys[0] += 1
        r0, rs1 = Decimal(c0).sqrt(), Decimal(s1).sqrt()
        rys = [Decimal(y).sqrt() for y in ys]
        prod = Decimal(1)
        for signs in itertools.product([1, -1], repeat=4):
            prod *= r0 + rs1 + sum(sg * ry for sg, ry in zip(signs, rys))
        qint = int(prod.to_integral_value())
        assert abs(prod - Decimal(qint)) < Decimal("1e-50")
        if qint != 0:
            vv = v2(qint)
            assert vv >= 8
            min_q2 = min(min_q2, vv)
    assert min_q2 == 8
    print(f"[OK] Random even-sum quarter-norm check k=3 (|S|=2): min v2 = {min_q2} == 2^(2k-3) = 8")

    print("ALL INDEPENDENT VERIFICATION CHECKS PASSED!")


if __name__ == "__main__":
    main()
