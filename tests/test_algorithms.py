from algorithms.cpu import schedule
from algorithms.memory import allocate
from algorithms.paging import replace_pages
from algorithms.deadlock import bankers
from algorithms.sync import producer_consumer

def test_fcfs_metrics():
    result = schedule("FCFS", [{"pid":"P1","arrival":0,"burst":4},{"pid":"P2","arrival":1,"burst":2}])
    assert result["metrics"][1]["waiting"] == 3

def test_round_robin_completes():
    result = schedule("Round Robin", [{"pid":"P1","arrival":0,"burst":3}], 2)
    assert result["metrics"][0]["completion"] == 3

def test_memory_allocation():
    result = allocate("First Fit", 50, [{"pid":"A","size":20}])
    assert result["used"] == 20 and result["free"] == 30

def test_paging_fault_count():
    result = replace_pages("FIFO", [1,2,1,3], 2)
    assert result["faults"] == 3

def test_bankers_safe_example():
    result = bankers([3,3,2],
        [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]],
        [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]])
    assert result["safe"] is True

def test_producer_consumer_drains_buffer():
    result = producer_consumer(2, ["A","B","C"])
    assert result["consumed"] == ["A","B","C"]
