# UCS 751 - Question 1

TARGET, PERIOD = 12, 4
INIT_STOCK = 12
DAILY_DEMAND = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
LEAD_DAYS = {4: 1, 8: 2, 12: 0}
C_ORDER, C_HOLD, C_SHORT = 120, 3, 25


def sim_inventory():
    on_hand = INIT_STOCK
    in_transit = []  # list of (arrival_day, qty)
    out_rows = []
    for d in range(1, len(DAILY_DEMAND) + 1):
        arrived = sum(q for arr_d, q in in_transit if arr_d == d)
        in_transit = [(arr_d, q) for arr_d, q in in_transit if arr_d > d]
        start_s = on_hand + arrived
        dem = DAILY_DEMAND[d - 1]
        end_s = max(start_s - dem, 0)
        lost = max(dem - start_s, 0)
        ord_q = lt = due = None
        if d % PERIOD == 0:
            pipeline = sum(q for _, q in in_transit)
            ord_q = TARGET - end_s - pipeline
            lt = LEAD_DAYS[d]
            due = d + lt + 1
            in_transit.append((due, ord_q))
        out_rows.append((d, arrived, start_s, dem, end_s, lost, ord_q, lt, due))
        on_hand = end_s
    return out_rows


def main():
    rows = sim_inventory()
    print("(a) Twelve-Day Simulation")
    print("Day  Recv  Start  Dem  End  Lost  Order  Lead  Due")
    for d, rec, st, dem, end, lost, q, lt, due in rows:
        print(f"{d:>3}  {rec:>4}  {st:>5}  {dem:>3}  {end:>3}  {lost:>4}  "
              f"{str(q) if q is not None else '-':>5}  "
              f"{str(lt) if lt is not None else '-':>4}  "
              f"{str(due) if due is not None else '-':>3}")

    sum_end = sum(r[4] for r in rows)
    sum_lost = sum(r[5] for r in rows)
    sum_dem = sum(DAILY_DEMAND)
    orders = [(r[0], r[6]) for r in rows if r[6] is not None]
    filled = sum_dem - sum_lost

    print("\n(b) Service Level and Cost")
    print(f"Mean ending stock = {sum_end}/12 = {sum_end / 12:.2f} units")
    print(f"Fill rate = {filled}/{sum_dem} = {100 * filled / sum_dem:.2f}% "
          f"({sum_lost} lost units on days 5, 9, 10)")
    ord_cost = len(orders) * C_ORDER
    hold_cost = sum_end * C_HOLD
    short_cost = sum_lost * C_SHORT
    print(f"Ordering: {len(orders)} x Rs {C_ORDER} = Rs {ord_cost} (day-12 order counts)")
    print(f"Holding: {sum_end} x Rs {C_HOLD} = Rs {hold_cost}")
    print(f"Shortage: {sum_lost} x Rs {C_SHORT} = Rs {short_cost}")
    print(f"Total cost = Rs {ord_cost + hold_cost + short_cost}")

    print("\n(c) Practical Drawbacks and Limitations")
    print("Models take time to build and need many runs for steady estimates. "
          "A run evaluates one policy rather than optimizing, and accuracy depends on "
          "realistic demand and lead times.")


if __name__ == "__main__":
    main()