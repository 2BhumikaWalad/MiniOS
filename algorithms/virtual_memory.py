def simulate_virtual_memory(references, frame_count, page_size=4096, tlb_capacity=4, algorithm="LRU"):
    refs=[int(x) for x in references]; frame_count=int(frame_count); page_size=int(page_size); tlb_capacity=int(tlb_capacity)
    if frame_count<1 or page_size<1 or tlb_capacity<0: return {"error":"Frame/page size must be positive; TLB capacity cannot be negative."}
    frames=[]; tlb=[]; page_table={}; faults=0; hits=0; tlb_hits=0; steps=[]
    for t,page in enumerate(refs):
        if page<0: return {"error":"Page numbers must be non-negative."}
        tlb_hit=page in tlb
        if tlb_hit: tlb_hits+=1; tlb.remove(page); tlb.append(page)
        if page in frames:
            hits+=1; outcome="Page hit"
            frames.remove(page); frames.append(page)
        else:
            faults+=1; outcome="Page fault"
            if len(frames)>=frame_count:
                if algorithm.upper()=="FIFO": victim=frames.pop(0)
                elif algorithm.upper()=="LRU": victim=frames.pop(0)
                else: return {"error":"Choose FIFO or LRU."}
                page_table[victim]={"present":False,"frame":None}
                if victim in tlb: tlb.remove(victim)
            frame=len(frames); frames.append(page); page_table[page]={"present":True,"frame":frame}
        if tlb_capacity:
            if page in tlb: tlb.remove(page)
            tlb.append(page)
            if len(tlb)>tlb_capacity: tlb.pop(0)
        steps.append({"time":t,"page":page,"result":outcome,"tlb":"TLB hit" if tlb_hit else "TLB miss",
                      "frames":frames[:],"page_table":{str(k):v.copy() for k,v in page_table.items()}})
    return {"steps":steps,"page_faults":faults,"page_hits":hits,"tlb_hits":tlb_hits,
            "tlb_misses":len(refs)-tlb_hits,"page_table":page_table}
