# UCS 751 - Question 3
import math
import random

POOL = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]


def bm_pair(a_u, b_u):
    rad = math.sqrt(-2.0 * math.log(a_u))
    ang = 2.0 * math.pi * b_u
    return rad * math.cos(ang), rad * math.sin(ang)


def pois_draws(rate_mean, u_list):
    bound = math.exp(-rate_mean)
    acc_prod, trace = 1.0, []
    for idx, u_val in enumerate(u_list, 1):
        acc_prod *= u_val
        trace.append((idx, u_val, acc_prod, acc_prod < bound))
        if acc_prod < bound:
            return idx - 1, trace
    raise ValueError("insufficient uniforms")


def weib_inv(u_val, scale, shape):
    return scale * ((-math.log(1.0 - u_val)) ** (1.0 / shape))


def erl_conv(rate, u_list):
    prod_u = math.prod(u_list)
    return -math.log(prod_u) / rate


def main():
    print("(a) Normal Variates Using Box-Muller")
    u1, u2 = POOL[0], POOL[1]
    z1, z2 = bm_pair(u1, u2)
    mean_x, sd_x = 50.0, math.sqrt(64.0)
    x1, x2 = mean_x + sd_x * z1, mean_x + sd_x * z2
    print(f"  U1={u1:.2f}, U2={u2:.2f} -> Z1={z1:.4f}, Z2={z2:.4f} (sigma={sd_x:.0f}, mean={mean_x:.0f})")
    print(f"  X1 = {x1:.2f}, X2 = {x2:.2f}")

    print("\n(b) Poisson Variate")
    thr = math.exp(-1.5)
    k_arr, trace = pois_draws(1.5, POOL[2:])
    print(f"  Mean = 1.5, exp(-1.5) = {thr:.4f}")
    for step_n, u_val, cur_p, hit in trace:
        print(f"  Draw {step_n}: U={u_val:.2f}, prod={cur_p:.4f}{' < ' + f'{thr:.4f}' if hit else ''}")
    print(f"  First product below {thr:.4f} is on draw {len(trace)}, so k = {k_arr} arrivals.")

    print("\n(c) Weibull and Erlang Variates")
    w_val = weib_inv(0.50, 2.0, 1.5)
    print(f"  Weibull: X = alpha[-ln(1 - U)]^(1/beta) (beta=1 gives Exp(alpha)); "
          f"alpha=2, beta=1.5, U=0.50 -> X = {w_val:.4f}")
    print("  Erlang-k: sum of k Exp(lambda) stages -> X = -ln(U1*...*Uk)/lambda")
    prng = random.Random(751)
    k_st, lam_r, sims = 3, 2.0, 100000
    samples = [erl_conv(lam_r, [prng.random() for _ in range(k_st)]) for _ in range(sims)]
    s_mean = sum(samples) / sims
    s_var = sum((v - s_mean) ** 2 for v in samples) / (sims - 1)
    print(f"  k=3, lambda=2: theory mean={k_st / lam_r:.2f}, var={k_st / (lam_r ** 2):.2f} "
          f"| sim mean={s_mean:.4f}, var={s_var:.4f}")


if __name__ == "__main__":
    main()