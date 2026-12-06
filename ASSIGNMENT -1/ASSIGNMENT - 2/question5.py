# UCS 751 - Question 5
import math
import random

BATCH_MEANS = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
T_95_DF7 = 2.365


def calc_ci(vals, t_val):
    cnt = len(vals)
    avg = sum(vals) / cnt
    sq_diff = sum((v - avg) ** 2 for v in vals)
    s_var = sq_diff / (cnt - 1)
    s_dev = math.sqrt(s_var)
    se = s_dev / math.sqrt(cnt)
    hw = t_val * se
    return avg, sq_diff, s_var, s_dev, se, hw


def compare_pairs(gen, n_pairs=50000):
    ind_means, anti_means = [], []
    for _ in range(n_pairs):
        u_a, u_b = gen.random(), gen.random()
        ind_means.append(0.5 * (math.exp(u_a) + math.exp(u_b)))
        anti_means.append(0.5 * (math.exp(u_a) + math.exp(1.0 - u_a)))

    def sample_var(arr):
        m = sum(arr) / len(arr)
        return sum((x - m) ** 2 for x in arr) / (len(arr) - 1)

    return sample_var(ind_means), sample_var(anti_means)


def main():
    print("(a) Confidence Interval from Eight Batch Means")
    avg, sq_diff, s_var, s_dev, se, hw = calc_ci(BATCH_MEANS, T_95_DF7)
    print(f"  Mean = {sum(BATCH_MEANS):.1f}/8 = {avg:.2f} min; s^2 = {sq_diff:.2f}/7 = {s_var:.5f}, "
          f"s = {s_dev:.4f} min")
    print(f"  SE = {se:.4f} min, half-width = {T_95_DF7} * {se:.4f} = {hw:.4f} min")
    print(f"  95% CI = [{avg - hw:.3f}, {avg + hw:.3f}] minutes")

    print("\n(b) Antithetic Variates")
    print("  Var[(X1 + X2)/2] = (Var(X1) + Var(X2) + 2*Cov(X1, X2))/4 = (sigma^2 / 2)(1 + rho)")
    print("  Pairing U and 1 - U on monotone X = exp(U) gives rho < 0, reducing variance vs. rho = 0.")
    v_ind, v_anti = compare_pairs(random.Random(751))
    print(f"  50,000 pairs: independent var = {v_ind:.5f}, antithetic var = {v_anti:.5f}")

    print("\n(c) Verification and Validation")
    print("  Verification: check code matches model (hand-trace early queue events; check M/M/1 L = rho/(1 - rho)).")
    print("  Validation: check model matches reality (compare simulated vs. real waits; check input sensitivity).")


if __name__ == "__main__":
    main()