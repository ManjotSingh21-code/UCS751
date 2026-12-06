# UCS751 Assignment 1 - Q1: Single-server FIFO queue simulation (Manjot Singh, 102303672)

GAPS = [0, 3, 2, 5, 1, 4, 6, 2]
DURATIONS = [4, 5, 3, 2, 6, 3, 4, 3]


def run_sim(gaps, durations):
    arr, prev_end, table = 0, 0, []
    for idx, (gap, dur) in enumerate(zip(gaps, durations), 1):
        arr += gap
        start = max(arr, prev_end)
        end = start + dur
        table.append((idx, "-" if idx == 1 else gap, arr, dur, start, end, start - arr, end - arr, start - prev_end))
        prev_end = end
    return table


def queue_area(table):
    events = []
    for _, _, arr, _, start, _, wait, _, _ in table:
        if wait > 0:
            events.extend([(arr, 1), (start, -1)])
    area = q = t_prev = 0
    for t_cur, delta in sorted(events):
        area += q * (t_cur - t_prev)
        q += delta
        t_prev = t_cur
    return area


def main():
    table = run_sim(GAPS, DURATIONS)
    print("(a) Hand-simulation table")
    print("".join(f"{h:>8}" for h in ["Cust", "Gap", "Arr", "Svc", "Start", "End", "Wq", "Sys", "Idle"]))
    for row in table:
        print("".join(f"{str(x):>8}" for x in row))

    n = len(table)
    w_sum = sum(r[6] for r in table)
    w_cnt = sum(1 for r in table if r[6] > 0)
    s_sum = sum(r[7] for r in table)
    busy = sum(DURATIONS)
    T = table[-1][5]
    print(f"\nTotals: svc={busy}, wait={w_sum}, sys={s_sum}, idle={sum(r[8] for r in table)}")

    print("\n(b) Performance metrics")
    print(f"Avg wait = {w_sum}/{n} = {w_sum/n:.3f} min | P(wait) = {w_cnt}/{n} = {w_cnt/n:.3f}")
    print(f"Avg in system = {s_sum}/{n} = {s_sum/n:.3f} min (check: {w_sum/n:.3f} + {busy/n:.3f} = {(w_sum+busy)/n:.3f})")
    print(f"Util = {busy}/{T} = {busy/T:.3f} | Avg wait if waiting = {w_sum}/{w_cnt} = {w_sum/w_cnt:.3f} min")
    print(f"Teller stays busy all {T} min; every customer after #1 arrives before prior service ends.")

    area = queue_area(table)
    print("\n(c) Time-weighted queue length")
    print(f"Area = {area} cust-min, Lq = {area}/{T} = {area/T:.3f} | Little's law: ({n}/{T})*({w_sum}/{n}) = {(n/T)*(w_sum/n):.3f}")
    print("Q(t) stays constant between events, so weighting by duration gives true average queue length\n"
          "(e.g., 3 waiting for 10 min = 30 cust-min vs. 1 min = 3 cust-min), unlike per-customer averages.")


if __name__ == "__main__":
    main()