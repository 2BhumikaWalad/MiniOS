def _normalize(processes):
    jobs=[]
    seen=set()
    for i,p in enumerate(processes):
        pid=str(p.get("pid",f"P{i+1}"))
        if pid in seen: raise ValueError(f"Duplicate process ID: {pid}")
        seen.add(pid)
        arrival=int(p.get("arrival",0)); burst=int(p.get("burst",1)); priority=int(p.get("priority",1))
        if arrival < 0 or burst <= 0: raise ValueError("Arrival must be >= 0 and burst must be > 0.")
        jobs.append({"pid":pid,"arrival":arrival,"burst":burst,"priority":priority})
    if not jobs: raise ValueError("Add at least one process.")
    return jobs

def _result(jobs, timeline, first, completion):
    rows=[]
    for p in jobs:
        ct=completion[p["pid"]]; tat=ct-p["arrival"]; wt=tat-p["burst"]
        rows.append({"pid":p["pid"],"completion":ct,"turnaround":tat,"waiting":wt,
                     "response":first[p["pid"]]-p["arrival"]})
    n=len(rows)
    return {"timeline":timeline,"metrics":rows,
            "averages":{k:round(sum(x[k] for x in rows)/n,3) for k in ("waiting","turnaround","response")},
            "throughput":round(n/max(1,max(completion.values())-min(p["arrival"] for p in jobs)),4)}

def srtf(processes):
    jobs=_normalize(processes); remaining={p["pid"]:p["burst"] for p in jobs}
    first={}; completion={}; timeline=[]; t=0; done=0; current=None; seg_start=0
    while done<len(jobs):
        ready=[p for p in jobs if p["arrival"]<=t and remaining[p["pid"]]>0]
        chosen=min(ready,key=lambda p:(remaining[p["pid"]],p["arrival"],p["pid"])) if ready else None
        pid=chosen["pid"] if chosen else "Idle"
        if pid!=current:
            if current is not None and t>seg_start: timeline.append({"pid":current,"start":seg_start,"end":t})
            current=pid; seg_start=t
        if chosen:
            first.setdefault(pid,t); remaining[pid]-=1
            if remaining[pid]==0: completion[pid]=t+1; done+=1
        t+=1
    if current is not None and t>seg_start: timeline.append({"pid":current,"start":seg_start,"end":t})
    return _result(jobs,timeline,first,completion)

def mlfq(processes, quanta=(2,4,8)):
    jobs=_normalize(processes)
    if not quanta or any(int(q)<=0 for q in quanta): raise ValueError("All queue quanta must be positive.")
    quanta=[int(q) for q in quanta]
    remaining={p["pid"]:p["burst"] for p in jobs}; first={}; completion={}
    queues=[[] for _ in quanta]; pending=sorted(jobs,key=lambda p:(p["arrival"],p["pid"]))
    idx=0; t=0; timeline=[]
    while len(completion)<len(jobs):
        while idx<len(pending) and pending[idx]["arrival"]<=t:
            queues[0].append(pending[idx]); idx+=1
        level=next((i for i,q in enumerate(queues) if q),None)
        if level is None:
            if idx<len(pending):
                nxt=pending[idx]["arrival"]
                if nxt>t: timeline.append({"pid":"Idle","start":t,"end":nxt})
                t=nxt
                continue
            break
        p=queues[level].pop(0); pid=p["pid"]; first.setdefault(pid,t)
        run=min(quanta[level],remaining[pid])
        start=t
        # Higher-priority arrivals interrupt a lower-level job at the next tick.
        for _ in range(run):
            t+=1; remaining[pid]-=1
            while idx<len(pending) and pending[idx]["arrival"]<=t:
                queues[0].append(pending[idx]); idx+=1
            if level>0 and queues[0] and remaining[pid]>0: break
            if remaining[pid]==0: break
        timeline.append({"pid":pid,"start":start,"end":t,"queue":level})
        if remaining[pid]==0: completion[pid]=t
        else: queues[min(level+1,len(queues)-1)].append(p)
    return _result(jobs,timeline,first,completion)
