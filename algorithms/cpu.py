def schedule(algorithm, processes, quantum=2):
    """Return execution timeline and common scheduling metrics."""
    if not processes:
        return {"error": "Add at least one process."}
    jobs = []
    for i, p in enumerate(processes):
        jobs.append({
            "pid": str(p.get("pid", f"P{i+1}")),
            "arrival": max(0, int(p.get("arrival", 0))),
            "burst": max(1, int(p.get("burst", 1))),
            "priority": int(p.get("priority", 1))
        })
    name = algorithm.upper()
    remaining = {p["pid"]: p["burst"] for p in jobs}
    first_start, completion, timeline = {}, {}, []
    time = 0

    def add(pid, start, end):
        if end > start:
            timeline.append({"pid": pid, "start": start, "end": end})

    if name == "FCFS":
        for p in sorted(jobs, key=lambda x: (x["arrival"], x["pid"])):
            start = max(time, p["arrival"])
            add("Idle", time, start)
            first_start[p["pid"]] = start
            end = start + p["burst"]
            add(p["pid"], start, end)
            completion[p["pid"]] = end
            time = end
    elif name in ("SJF", "PRIORITY"):
        pending = jobs[:]
        while pending:
            ready = [p for p in pending if p["arrival"] <= time]
            if not ready:
                nxt = min(p["arrival"] for p in pending)
                add("Idle", time, nxt); time = nxt
                continue
            if name == "SJF":
                chosen = min(ready, key=lambda p: (p["burst"], p["arrival"], p["pid"]))
            else:
                chosen = min(ready, key=lambda p: (p["priority"], p["arrival"], p["pid"]))
            start = time
            first_start.setdefault(chosen["pid"], start)
            time += chosen["burst"]
            add(chosen["pid"], start, time)
            completion[chosen["pid"]] = time
            pending.remove(chosen)
    elif name == "ROUND ROBIN":
        q = max(1, quantum)
        pending = sorted(jobs, key=lambda p: (p["arrival"], p["pid"]))
        ready, idx = [], 0
        while idx < len(pending) or ready:
            if not ready and idx < len(pending) and time < pending[idx]["arrival"]:
                add("Idle", time, pending[idx]["arrival"])
                time = pending[idx]["arrival"]
            while idx < len(pending) and pending[idx]["arrival"] <= time:
                ready.append(pending[idx]); idx += 1
            if not ready:
                continue
            p = ready.pop(0)
            first_start.setdefault(p["pid"], time)
            run = min(q, remaining[p["pid"]])
            start = time; time += run; remaining[p["pid"]] -= run
            add(p["pid"], start, time)
            while idx < len(pending) and pending[idx]["arrival"] <= time:
                ready.append(pending[idx]); idx += 1
            if remaining[p["pid"]] > 0:
                ready.append(p)
            else:
                completion[p["pid"]] = time
    else:
        return {"error": "Choose FCFS, SJF, Priority, or Round Robin."}

    metrics = []
    for p in jobs:
        ct = completion[p["pid"]]
        tat = ct - p["arrival"]
        wt = tat - p["burst"]
        metrics.append({"pid": p["pid"], "completion": ct, "turnaround": tat,
                        "waiting": wt, "response": first_start[p["pid"]] - p["arrival"]})
    n = len(metrics)
    return {"algorithm": algorithm, "timeline": timeline, "metrics": metrics,
            "averages": {k: round(sum(m[k] for m in metrics)/n, 2)
                         for k in ("waiting", "turnaround", "response")}}
