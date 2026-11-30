def allocate(algorithm, memory_size, processes):
    """Contiguous allocation demonstration; each process is placed in one free hole."""
    holes = [{"start": 0, "size": max(1, memory_size), "free": True, "pid": None}]
    results = []
    for i, item in enumerate(processes):
        pid = str(item.get("pid", f"P{i+1}"))
        size = max(1, int(item.get("size", 1)))
        candidates = [(idx, h) for idx, h in enumerate(holes) if h["free"] and h["size"] >= size]
        if not candidates:
            results.append({"pid": pid, "size": size, "status": "Not allocated"})
            continue
        if algorithm == "Best Fit":
            idx, hole = min(candidates, key=lambda x: x[1]["size"])
        elif algorithm == "Worst Fit":
            idx, hole = max(candidates, key=lambda x: x[1]["size"])
        elif algorithm == "First Fit":
            idx, hole = candidates[0]
        else:
            return {"error": "Choose First Fit, Best Fit, or Worst Fit."}
        start = hole["start"]
        allocated = {"start": start, "size": size, "free": False, "pid": pid}
        remainder = hole["size"] - size
        replacement = [allocated]
        if remainder:
            replacement.append({"start": start + size, "size": remainder, "free": True, "pid": None})
        holes[idx:idx+1] = replacement
        results.append({"pid": pid, "size": size, "start": start, "status": "Allocated"})
    return {"algorithm": algorithm, "blocks": holes, "results": results,
            "used": sum(h["size"] for h in holes if not h["free"]),
            "free": sum(h["size"] for h in holes if h["free"])}
