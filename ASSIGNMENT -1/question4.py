# UCS 751 - Question 4

P_SET = ["A_idle", "A_critical", "Mutex", "B_idle", "B_critical"]
T_SET = ["A_enters", "A_exits", "B_enters", "B_exit"]

IN_ARCS = {
    "A_enters": ["A_idle", "Mutex"],
    "A_exits": ["A_critical"],
    "B_enters": ["B_idle", "Mutex"],
    "B_exit": ["B_critical"],
}
OUT_ARCS = {
    "A_enters": ["A_critical"],
    "A_exits": ["A_idle", "Mutex"],
    "B_enters": ["B_critical"],
    "B_exit": ["B_idle", "Mutex"],
}
INIT_MARK = (1, 0, 1, 1, 0)


def build_incidence():
    mat = []
    for tr in T_SET:
        mat.append([OUT_ARCS[tr].count(pl) - IN_ARCS[tr].count(pl) for pl in P_SET])
    return mat


def reach_states(mat):
    req = [[IN_ARCS[tr].count(pl) for pl in P_SET] for tr in T_SET]
    visited, frontier = {INIT_MARK}, [INIT_MARK]
    while frontier:
        cur_m = frontier.pop()
        for idx in range(len(T_SET)):
            if all(cur_m[k] >= req[idx][k] for k in range(len(P_SET))):
                nxt_m = tuple(cur_m[k] + mat[idx][k] for k in range(len(P_SET)))
                if nxt_m not in visited:
                    visited.add(nxt_m)
                    frontier.append(nxt_m)
    return visited


def evolve_rule90(start_row, num_steps):
    size = len(start_row)
    traj = ["".join(map(str, start_row))]
    prev = list(start_row)
    for _ in range(num_steps):
        nxt = [prev[(i - 1) % size] ^ prev[(i + 1) % size] for i in range(size)]
        prev = nxt
        traj.append("".join(map(str, prev)))
    return traj


def main():
    print("(a) Petri Net for Mutual Exclusion: (P, T, F, W, M0)")
    print("  P  =", P_SET)
    print("  T  =", T_SET)
    arcs = [(pl, tr) for tr in T_SET for pl in IN_ARCS[tr]] + [
        (tr, pl) for tr in T_SET for pl in OUT_ARCS[tr]
    ]
    print("  F  =", arcs)
    print("  W  = 1 for each arc; M0 =", INIT_MARK)

    inc = build_incidence()
    print("\n  Incidence matrix:")
    print("             " + "".join(f"{pl:>12}" for pl in P_SET))
    for tr, r in zip(T_SET, inc):
        print(f"  {tr:>10} " + "".join(f"{val:>12d}" for val in r))

    inv = [0, 1, 1, 0, 1]
    dot = [sum(x * y for x, y in zip(r, inv)) for r in inc]
    print(f"\n  Invariant check (A_critical + Mutex + B_critical): dot = {dot}")
    print("  Token sum across {A_critical, Mutex, B_critical} stays 1, so both")
    print("  critical sections cannot hold a token at once.")

    reach = reach_states(inc)
    print("  Reachable markings:", sorted(reach))

    print("\n(b) State-Space Size")
    print("  A DFA may need up to k^n states for n processes with k states each.")
    print("  A Petri net shows process combinations through token positions, and")
    print("  tracking the mutex token is enough to show mutual exclusion.")

    print("\n(c) Rule 90 on Nine Cells")
    for step_idx, line in enumerate(evolve_rule90([0, 0, 0, 0, 1, 0, 0, 0, 0], 3)):
        print(f"  Step {step_idx}: {line}")

    bad_row = [0, 0, 0, 0, 1, 0, 0, 0, 0]
    for i in range(len(bad_row)):
        bad_row[i] = bad_row[(i - 1) % 9] ^ bad_row[(i + 1) % 9]
    print("  In-place update (wrong):", "".join(map(str, bad_row)))
    print("  Keep the old row while filling a second row; left-to-right in-place")
    print("  updates can read a left neighbor that was already updated.")


if __name__ == "__main__":
    main()