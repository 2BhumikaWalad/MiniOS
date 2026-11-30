def producer_consumer(capacity, items):
    """Deterministic queue simulation illustrating bounded-buffer behavior."""
    if capacity < 1:
        return {"error": "Capacity must be at least 1."}
    buffer, events, consumed = [], [], []
    for item in items:
        if len(buffer) == capacity:
            removed = buffer.pop(0)
            consumed.append(removed)
            events.append({"action": "Consumer removes", "item": removed, "buffer": buffer[:]})
        buffer.append(item)
        events.append({"action": "Producer adds", "item": item, "buffer": buffer[:]})
    while buffer:
        removed = buffer.pop(0)
        consumed.append(removed)
        events.append({"action": "Consumer removes", "item": removed, "buffer": buffer[:]})
    return {"capacity": capacity, "events": events, "consumed": consumed,
            "note": "This is a step-by-step logical simulation, not real parallel threads."}
