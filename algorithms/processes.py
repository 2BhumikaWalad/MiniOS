def simulate_processes(processes):
    """Show a simple process lifecycle; this does not create OS processes."""
    allowed = ["New", "Ready", "Running", "Waiting", "Terminated"]
    output = []
    for i, p in enumerate(processes):
        pid = str(p.get("pid", f"P{i+1}"))
        state = p.get("state", "Ready")
        if state not in allowed:
            return {"error": f"Invalid state for {pid}. Choose: {', '.join(allowed)}."}
        output.append({"pid": pid, "state": state})
    return {"states": output, "allowed_states": allowed,
            "note": "These are simulated process states; no real OS process is started or stopped."}
