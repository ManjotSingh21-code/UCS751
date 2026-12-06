# UCS 751 - Question 2
import math

MULT, INC, MOD, INIT = 9, 5, 16, 3
CRIT_5 = 0.565


def prime_divs(num):
    factors, div = set(), 2
    while div * div <= num:
        while num % div == 0:
            factors.add(div)
            num //= div
        div += 1
    if num > 1:
        factors.add(num)
    return sorted(factors)


def gen_states(a, c, m, seed, steps):
    cur = seed
    out = []
    for _ in range(steps):
        cur = (a * cur + c) % m
        out.append(cur)
    return out


def calc_ks(vals):
    s_vals = sorted(vals)
    cnt = len(s_vals)
    table = []
    for idx, v in enumerate(s_vals, 1):
        table.append((idx, v, idx / cnt - v, v - (idx - 1) / cnt))
    return table, max(r[2] for r in table), max(r[3] for r in table)


def main():
    print("(a) Full Period")
    print(f"gcd({INC}, {MOD}) = {math.gcd(INC, MOD)}; prime factor of {MOD} is {prime_divs(MOD)[0]} "
          f"(divides {MULT - 1} = 8); 4 divides both {MOD} and {MULT - 1} = 8.")
    cycle = gen_states(MULT, INC, MOD, INIT, MOD)
    print(f"All Hull-Dobell checks hold, so full period is {MOD} "
          f"(returns to seed {INIT} after {cycle.index(INIT) + 1} steps).")

    print("\n(b) First Eight Values")
    states = gen_states(MULT, INC, MOD, INIT, 8)
    prev_x = INIT
    u_nums = []
    for step, x_val in enumerate(states, 1):
        u_val = x_val / MOD
        u_nums.append(u_val)
        print(f"  n={step}: ({MULT}*{prev_x} + {INC}) mod {MOD} = {x_val:>2} -> R = {u_val:.4f}")
        prev_x = x_val

    print("\n(c) Kolmogorov-Smirnov Test")
    ks_rows, d_pos, d_neg = calc_ks(u_nums[:5])
    print("  Rank i  Sorted R(i)   i/5 - R(i)   R(i) - (i-1)/5")
    for idx, v, dp, dm in ks_rows:
        print(f"    {idx}       {v:.4f}       {dp:+.4f}         {dm:+.4f}")
    d_stat = max(d_pos, d_neg)
    print(f"D+ = {d_pos:.4f}, D- = {d_neg:.4f}, so D = {d_stat:.4f} "
          f"(< {CRIT_5} at 5% level -> fail to reject uniformity; 5 values give little evidence).")

    print("\n(d) Dependence Between Consecutive Values")
    print("A KS test only checks one-dimensional uniformity, not independence across consecutive values.")
    print("Plotted as (x, y, z) triplets, RANDU (X(n+2) = 6*X(n+1) - 9*X(n) mod 2^31) "
          "puts points onto just 15 parallel planes.")
    print("A spectral test detects this multidimensional pattern.")

    # Quick check on RANDU recurrence and planes
    m_randu, x_r, r_seq = 2 ** 31, 1, []
    for _ in range(50000):
        x_r = (65539 * x_r) % m_randu
        r_seq.append(x_r)
    holds = all((r_seq[i + 2] - 6 * r_seq[i + 1] + 9 * r_seq[i]) % m_randu == 0
                for i in range(len(r_seq) - 2))
    n_planes = len({round((9 * r_seq[i] - 6 * r_seq[i + 1] + r_seq[i + 2]) / m_randu)
                    for i in range(len(r_seq) - 2)})
    print(f"[Check] RANDU recurrence holds = {holds}, planes = {n_planes}")


if __name__ == "__main__":
    main()