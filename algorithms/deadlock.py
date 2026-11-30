def bankers(available, allocation, maximum):
    """Safety check for the Banker's algorithm."""
    n = len(allocation)
    if n == 0 or len(maximum) != n or any(len(a) != len(available) for a in allocation):
        return {"error": "Allocation and maximum matrices must have matching dimensions."}
    if any(len(m) != len(available) for m in maximum):
        return {"error": "Maximum matrix dimensions do not match available resources."}
    need = [[maximum[i][j] - allocation[i][j] for j in range(len(available))] for i in range(n)]
    if any(x < 0 for row in need for x in row):
        return {"error": "Maximum claim cannot be less than current allocation."}
    work, finish, sequence = available[:], [False]*n, []
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(len(work))):
                work = [work[j] + allocation[i][j] for j in range(len(work))]
                finish[i] = True
                sequence.append(f"P{i}")
                changed = True
    safe = all(finish)
    return {"safe": safe, "sequence": sequence if safe else [],
            "need": need, "message": "Safe state" if safe else "Unsafe state: no safe sequence found"}
