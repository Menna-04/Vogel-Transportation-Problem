def vogel_vam(cost, supply, demand):
    """
    Vogel's Approximation Method (VAM) for a balanced transportation problem.
    Returns: (allocation_matrix, total_cost)
    """
    m, n = len(supply), len(demand)
    supply = supply[:]   
    demand = demand[:]   

    active_rows = [True] * m
    active_cols = [True] * n
    alloc = [[0] * n for _ in range(m)]

    def penalty_for_row(i):
        values = sorted(cost[i][j] for j in range(n) if active_cols[j])
        if len(values) == 1:
            return values[0]
        return values[1] - values[0]

    def penalty_for_col(j):
        values = sorted(cost[i][j] for i in range(m) if active_rows[i])
        if len(values) == 1:
            return values[0]
        return values[1] - values[0]

    def min_cost_col_in_row(i):
        return min((j for j in range(n) if active_cols[j]), key=lambda j: cost[i][j])

    def min_cost_row_in_col(j):
        return min((i for i in range(m) if active_rows[i]), key=lambda i: cost[i][j])

    while any(active_rows) and any(active_cols):
        row_penalties = [penalty_for_row(i) if active_rows[i] else None for i in range(m)]
        col_penalties = [penalty_for_col(j) if active_cols[j] else None for j in range(n)]

        best_row_pen = max((p for p in row_penalties if p is not None), default=-1)
        best_col_pen = max((p for p in col_penalties if p is not None), default=-1)

        # Choose the highest penalty; if tie, choose a row (same idea as your code).
        if best_row_pen >= best_col_pen:
            i = max(
                (idx for idx, p in enumerate(row_penalties) if p is not None),
                key=lambda idx: row_penalties[idx]
            )
            j = min_cost_col_in_row(i)
        else:
            j = max(
                (idx for idx, p in enumerate(col_penalties) if p is not None),
                key=lambda idx: col_penalties[idx]
            )
            i = min_cost_row_in_col(j)

        x = min(supply[i], demand[j])
        alloc[i][j] = x
        supply[i] -= x
        demand[j] -= x 

        if supply[i] == 0:
            active_rows[i] = False
        if demand[j] == 0:
            active_cols[j] = False

    total_cost = sum(cost[i][j] * alloc[i][j] for i in range(m) for j in range(n))
    return alloc, total_cost


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid integer.")


def read_int_list(prompt, length):
    while True:
        parts = input(prompt).split()
        try:
            nums = [int(x) for x in parts]
        except ValueError:
            print("Please enter integers separated by spaces.")
            continue

        if len(nums) != length:
            print(f"Please enter exactly {length} integers.")
            continue

        return nums


def main():
    print("=== Vogel's Approximation Method (VAM) - Balanced Transportation Problem ===")

    m = read_int("Number of sources (rows): ")
    n = read_int("Number of destinations (cols): ")

    supply = read_int_list(f"Enter supply ({m} integers): ", m)
    demand = read_int_list(f"Enter demand ({n} integers): ", n)

    if sum(supply) != sum(demand):
        print(f"Problem is NOT balanced (total supply={sum(supply)}, total demand={sum(demand)}).")
        print("Add a dummy source/destination to balance it, then try again.")
        return

    print(f"\nEnter the cost matrix row by row ({m} rows, each has {n} integers):")
    cost = [read_int_list(f"Costs for source {i + 1}: ", n) for i in range(m)]

    allocation, total = vogel_vam(cost, supply, demand)

    print("\n--- Allocation Matrix ---")
    for row in allocation:
        print(" ".join(f"{x:>6}" for x in row))

    print("\nTotal Cost =", total)


if __name__ == "__main__":
    main()
