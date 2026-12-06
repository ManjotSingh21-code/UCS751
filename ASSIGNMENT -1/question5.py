# UCS 751 - Question 5
import math
import random

Z_VAL, SD_VAL, MAX_HW, PILOT_N = 1.96, 620, 80, 40


def sim_merge(gen, trials=50000):
    acc = 0.0
    for _ in range(trials):
        acc += max(gen.gauss(10.0, 2.0), gen.gauss(10.0, 2.0))
    return acc / trials


def main():
    print("(a) How Many Runs Are Needed?")
    raw_n = (Z_VAL * SD_VAL / MAX_HW) ** 2
    needed_n = math.ceil(raw_n)
    extra_n = needed_n - PILOT_N
    hw_pilot = Z_VAL * SD_VAL / math.sqrt(PILOT_N)
    hw_final = Z_VAL * SD_VAL / math.sqrt(needed_n)
    print(f"  n = (1.96 * 620 / 80)^2 = {raw_n:.2f} -> {needed_n} total runs ({extra_n} more than {PILOT_N}).")
    print(f"  Half-width drops from {hw_pilot:.2f} (40 runs) to {hw_final:.2f} ({needed_n} runs).")
    print("  Half-width scales with 1/sqrt(n), so halving half-width requires 4x as many runs.")

    print("\n(b) Terminating and Steady-State Simulations")
    print("  Daily bank simulation is terminating (starts at opening, stops at closing -> independent days).")
    print("  Continuous 24/7 factory is steady-state (remove initial empty-system bias with warm-up).")
    print("  Replication-deletion: run independent replications, drop warm-up in each, average per run.")
    print("  Batch means: run one long simulation, drop warm-up once, split remaining data into batches.")

    print("\n(c) Merge-Event Bias and Common Random Numbers")
    avg_merge = sim_merge(random.Random(751))
    print(f"  Completion is max(X, Y); E[max(X, Y)] >= max(E[X], E[Y]).")
    print(f"  Two paths ~ N(10, 2^2): deterministic = 10.00 days vs. 50,000 runs = {avg_merge:.2f} days.")
    print("  CRN uses identical demand and lead-time draws across policies so positive covariance")
    print("  reduces Var(C1 - C2) = Var(C1) + Var(C2) - 2*Cov(C1, C2); separate streams keep demands aligned.")


if __name__ == "__main__":
    main()