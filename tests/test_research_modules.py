from algorithms.cpu_advanced import srtf, mlfq
from algorithms.disk import schedule_disk
from algorithms.virtual_memory import simulate_virtual_memory
from algorithms.sync_real import run_bounded_buffer

def test_srtf_finishes_all():
    r=srtf([{"pid":"A","arrival":0,"burst":5},{"pid":"B","arrival":1,"burst":2}])
    assert len(r["metrics"])==2
    assert all(x["completion"]>0 for x in r["metrics"])

def test_mlfq_finishes_all():
    r=mlfq([{"pid":"A","arrival":0,"burst":5},{"pid":"B","arrival":1,"burst":2}])
    assert len(r["metrics"])==2

def test_disk_sstf_movement():
    r=schedule_disk("SSTF",[10,20,70],50,100)
    assert r["total_movement"]==80

def test_virtual_memory_counts():
    r=simulate_virtual_memory([1,2,1,3],2,tlb_capacity=2)
    assert r["page_faults"]==3

def test_real_sync_preserves_items():
    r=run_bounded_buffer(["x","y","z"],2,0)
    assert r["consumed"]==["x","y","z"]
