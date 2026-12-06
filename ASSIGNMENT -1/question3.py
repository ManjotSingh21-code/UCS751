# UCS 751 - Question 3
import math
import random

DRAWS = [0.20, 0.75, 0.40, 0.85, 0.15]


def inv_exp(u_val, avg):
    return -avg * math.log(1.0 - u_val)


def mix_variate(u_type, u_val):
    if u_type <= 0.65:
        return "Standard", 2.0 + 4.0 * u_val
    return "Complex", inv_exp(u_val, 10.0)


def ar_sample(gen):
    draws_used = 0
    while True:
        cand, thresh = gen.random(), gen.random()
        draws_used += 2
        if thresh <= cand * cand:
            return cand, draws_used


def main():
    print("(a) Inverse Transform for Exponential Service Times")
    print(f"Mean = 5 min (lambda = 0.2), F(x) = 1 - exp(-x/5) => X = -5 ln(1 - U)")
    for idx in range(3):
        u_cur = DRAWS[idx]
        print(f"  U = {u_cur:.2f}: -5 ln({1.0 - u_cur:.2f}) = {inv_exp(u_cur, 5.0):.4f} min")

    print("\n(b) Composition Method")
    print("First draw U selects ticket type (<= 0.65 Standard: 2 + 4V; > 0.65 Complex: -10 ln(1 - V)).")
    t_type, svc = mix_variate(DRAWS[3], DRAWS[4])
    print(f"U = {DRAWS[3]:.2f} > 0.65 ({t_type}), V = {DRAWS[4]:.2f} => "
          f"-10 ln({1.0 - DRAWS[4]:.2f}) = {svc:.4f} min")

    print("\n(c) Acceptance-Rejection")
    bound = 3.0
    print(f"f(x) = 3x^2, g(x) = 1 on [0, 1] => max f(x)/g(x) = {bound:.0f} at x = 1, so c = {bound:.0f}.")
    print("Accept candidate Y if U <= f(Y)/(c * g(Y)) = Y^2; otherwise draw a fresh pair.")
    for pair_idx in (0, 2):
        y_val, u_val = DRAWS[pair_idx], DRAWS[pair_idx + 1]
        cut = y_val * y_val
        status = "accepted" if u_val <= cut else "rejected"
        print(f"  (Y, U) = ({y_val:.2f}, {u_val:.2f}): threshold Y^2 = {cut:.2f} -> {status}")

    print(f"P(accept) = 1/c = 1/3 (~3 attempts or 6 uniform draws per accepted value).")
    rng = random.Random(751)
    samples, total_u = [], 0
    for _ in range(100000):
        val, used = ar_sample(rng)
        samples.append(val)
        total_u += used
    print(f"100,000-sample check: avg draws = {total_u / 100000:.3f}, "
          f"sample mean = {sum(samples) / 100000:.4f} (theoretical mean = 0.75)")


if __name__ == "__main__":
    main()