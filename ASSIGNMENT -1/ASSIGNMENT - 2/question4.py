# UCS 751 - Question 4

Q_STATES = [0, 5, 10, 15, 20, 25]
OUT_MAP = {
    0: "None", 5: "None", 10: "None", 15: "None",
    20: "Ticket", 25: "Ticket and Rs 5 change",
}
DONE_STATES = {20, 25}


def step_moore(cur_q, coin_val):
    base = 0 if cur_q in DONE_STATES else cur_q
    return base + coin_val


def trace_coins(seq):
    cur = 0
    path = [cur]
    for c in seq:
        cur = step_moore(cur, c)
        path.append(cur)
    return path


ROAD_LEN, MAX_V = 12, 4


def traffic_tick(xs, vs, slow_mask):
    cnt = len(xs)
    gaps = [(xs[(i + 1) % cnt] - xs[i] - 1) % ROAD_LEN for i in range(cnt)]
    acc_v = [min(v + 1, MAX_V) for v in vs]
    brk_v = [min(v, g) for v, g in zip(acc_v, gaps)]
    fin_v = [max(v - 1, 0) if sl else v for v, sl in zip(brk_v, slow_mask)]
    next_xs = [(p + v) % ROAD_LEN for p, v in zip(xs, fin_v)]
    return gaps, acc_v, brk_v, fin_v, next_xs


def main():
    print("(a) Rs 20 Parking Ticket Machine")
    print("  State   +Rs5   +Rs10  Output")
    for st in Q_STATES:
        print(f"  q{st:<2}     q{step_moore(st, 5):<2}    q{step_moore(st, 10):<2}    {OUT_MAP[st]}")
    sample_tr = trace_coins([5, 10, 10])
    print("  Sample [5, 10, 10]: " + " -> ".join(f"q{s}" for s in sample_tr)
          + f" => {OUT_MAP[sample_tr[-1]]}")

    print("\n(b) Petri Net Properties")
    print("  Boundedness: at most k tokens per place in any reachable marking (1-bounded = safe).")
    print("  Liveness: each transition remains potentially firable from every reachable marking.")
    print("  Deadlock: no enabled transition in a marking; deadlock-free can still have dead transitions.")
    print("  Concurrency & conflict: concurrent transitions fire independently; conflicting ones share tokens (e.g., mutex).")

    print("\n(c) One Nagel-Schreckenberg Update")
    xs, vs = [1, 5, 9], [3, 2, 4]
    slow_mask = [False, True, False]
    gaps, acc_v, brk_v, fin_v, next_xs = traffic_tick(xs, vs, slow_mask)
    print("  Car  Pos  Vel  Gap  Accel  Brake  Final  NextPos")
    for idx in range(len(xs)):
        print(f"   {idx + 1}    {xs[idx]:>2}   {vs[idx]:>2}   {gaps[idx]:>3}    "
              f"{acc_v[idx]:>3}    {brk_v[idx]:>3}     {fin_v[idx]:>2}      {next_xs[idx]:>2}")
    print("  Car 3 wraps 9 + 3 = 12 -> cell 0; random slowdowns can ripple backward into jams.")


if __name__ == "__main__":
    main()