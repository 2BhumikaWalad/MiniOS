def schedule_disk(algorithm, requests, head, disk_size=200, direction="right"):
    req=[int(x) for x in requests]; head=int(head); disk_size=int(disk_size)
    if disk_size<2 or not 0<=head<disk_size: return {"error":"Head must be within disk bounds."}
    if any(x<0 or x>=disk_size for x in req): return {"error":"Every request must be within disk bounds."}
    name=algorithm.upper(); order=[]; path=[head]
    if name=="FCFS": order=req[:]
    elif name=="SSTF":
        pending=req[:]; cur=head
        while pending:
            x=min(pending,key=lambda v:(abs(v-cur),v)); order.append(x); pending.remove(x); cur=x
    elif name in ("SCAN","C-SCAN","LOOK"):
        left=sorted([x for x in req if x<head]); right=sorted([x for x in req if x>=head])
        if direction=="right":
            order=right[:]
            if name=="SCAN" and (not order or order[-1]!=disk_size-1): order.append(disk_size-1)
            if name=="C-SCAN":
                order.append(disk_size-1); order.append(0); order += sorted(left)
            else: order += sorted(left,reverse=True)
        else:
            order=sorted(left,reverse=True)
            if name=="SCAN": order.append(0)
            if name=="C-SCAN": order.append(0); order.append(disk_size-1); order += right
            else: order += right
        if name=="LOOK":
            order=[x for x in order if 0<=x<disk_size]
    else: return {"error":"Choose FCFS, SSTF, SCAN, C-SCAN, or LOOK."}
    for x in order:
        if not path or path[-1]!=x: path.append(x)
    movement=sum(abs(path[i]-path[i-1]) for i in range(1,len(path)))
    return {"algorithm":algorithm,"order":order,"head_path":path,"total_movement":movement}
