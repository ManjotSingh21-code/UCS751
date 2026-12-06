# UCS 751 - Question 2
import math

SAMPLES = [
    0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
    0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28,
]
CUTOFF_CHI2 = 7.815
CUTOFF_Z = 1.96


def bin_chi2(vals, num_bins):
    n = len(vals)
    exp_cnt = n / num_bins
    buckets = [[] for _ in range(num_bins)]
    for x in vals:
        idx = min(int(x * num_bins), num_bins - 1)
        buckets[idx].append(x)
    parts = [((len(b) - exp_cnt) ** 2) / exp_cnt for b in buckets]
    return buckets, exp_cnt, parts, sum(parts)


def get_runs(vals):
    dirs = ["+" if nxt > cur else "-" for cur, nxt in zip(vals, vals[1:])]
    run_list = []
    for ch in dirs:
        if run_list and run_list[-1][-1] == ch:
            run_list[-1] += ch
        else:
            run_list.append(ch)
    return dirs, run_list


def main():
    print("(a) Chi-Square Uniformity Test")
    buckets, exp_cnt, parts, stat_chi2 = bin_chi2(SAMPLES, 4)
    ranges = ["[0.00, 0.25)", "[0.25, 0.50)", "[0.50, 0.75)", "[0.75, 1.00]"]
    print(f"  {'Bin':<14} {'Obs':>3} {'Exp':>4} {'(O-E)^2/E':>10}")
    for rng, bkt, p in zip(ranges, buckets, parts):
        print(f"  {rng:<14} {len(bkt):>3} {exp_cnt:>4.0f} {p:>10.2f}")
    print(f"  Total chi-square = {stat_chi2:.2f} (df=3, 5% cutoff={CUTOFF_CHI2}) -> "
          f"{'fail to reject uniformity' if stat_chi2 < CUTOFF_CHI2 else 'reject uniformity'}.")

    print("\n(b) Runs Up and Down")
    dirs, run_list = get_runs(SAMPLES)
    cnt_n = len(SAMPLES)
    num_runs = len(run_list)
    mean_r = (2 * cnt_n - 1) / 3
    var_r = (16 * cnt_n - 29) / 90
    sd_r = math.sqrt(var_r)
    z_val = (num_runs - mean_r) / sd_r
    print("  Runs:", "".join(f"({r})" for r in run_list), f"-> {num_runs} runs")
    print(f"  E[R]={mean_r:.0f}, Var(R)={var_r:.4f}, SD(R)={sd_r:.4f}, z={z_val:.4f}")
    print(f"  |z|={abs(z_val):.4f} < {CUTOFF_Z} -> "
          f"{'fail to reject independence at 5% level' if abs(z_val) < CUTOFF_Z else 'reject independence'}.")

    print("\n(c) What the Tests Tell Us")
    print("  Chi-square checks bin counts and runs checks sign changes; passing both on N=20 "
          "can still miss lagged dependence.")
    print("  LCG period is at most modulus m, whereas Mersenne Twister has period 2^19937 - 1 "
          "and 623-D equidistribution at 32-bit precision; both are seed-deterministic.")


if __name__ == "__main__":
    main()