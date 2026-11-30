def replace_pages(algorithm, references, frame_count):
    refs = [int(x) for x in references]
    if frame_count < 1:
        return {"error": "Frame count must be at least 1."}
    frames, steps, faults, pointer = [], [], 0, 0
    name = algorithm.upper()
    if name not in ("FIFO", "LRU", "OPTIMAL"):
        return {"error": "Choose FIFO, LRU, or Optimal."}
    last_used = {}
    for i, page in enumerate(refs):
        hit = page in frames
        replaced = None
        if not hit:
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            else:
                if name == "FIFO":
                    victim_idx = pointer % frame_count
                    pointer += 1
                elif name == "LRU":
                    victim = min(frames, key=lambda x: last_used.get(x, -1))
                    victim_idx = frames.index(victim)
                else:
                    future = refs[i+1:]
                    distances = {x: (future.index(x) if x in future else float("inf")) for x in frames}
                    victim = max(frames, key=lambda x: distances[x])
                    victim_idx = frames.index(victim)
                replaced = frames[victim_idx]
                frames[victim_idx] = page
        last_used[page] = i
        steps.append({"reference": page, "frames": frames[:], "result": "Hit" if hit else "Fault",
                      "replaced": replaced})
    return {"algorithm": algorithm, "steps": steps, "faults": faults,
            "hits": len(refs)-faults, "total": len(refs)}
