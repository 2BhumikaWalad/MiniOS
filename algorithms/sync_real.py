from threading import Thread, Semaphore, Lock
from queue import Queue
from time import sleep

def run_bounded_buffer(items, capacity=3, delay=0.001):
    """A real producer and consumer thread coordinated by semaphores and a lock."""
    if capacity<1: raise ValueError("Capacity must be at least 1.")
    q=Queue(maxsize=capacity); empty=Semaphore(capacity); full=Semaphore(0); lock=Lock()
    events=[]; consumed=[]
    def producer():
        for item in items:
            empty.acquire()
            with lock: q.put(item); events.append({"thread":"Producer","action":"put","item":item,"size":q.qsize()})
            full.release(); sleep(delay)
    def consumer():
        for _ in items:
            full.acquire()
            with lock: item=q.get(); consumed.append(item); events.append({"thread":"Consumer","action":"get","item":item,"size":q.qsize()})
            empty.release(); sleep(delay)
    pt=Thread(target=producer,name="MiniOS-Producer")
    ct=Thread(target=consumer,name="MiniOS-Consumer")
    pt.start(); ct.start(); pt.join(); ct.join()
    return {"events":events,"consumed":consumed,"capacity":capacity,
            "producer_thread":pt.name,"consumer_thread":ct.name}
