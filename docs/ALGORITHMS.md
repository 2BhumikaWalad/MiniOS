# Algorithm notes and complexity

| Area | Algorithms | Typical time complexity / note |
|---|---|---|
| CPU | FCFS | O(n log n) for sorting arrivals |
| CPU | Non-preemptive SJF / Priority | O(n²) in this straightforward selection implementation |
| CPU | Round Robin | O(total CPU time / quantum + n) in this tick/list-oriented implementation |
| CPU | SRTF | O(T·n), where T is simulated time |
| CPU | MLFQ | Depends on simulated ticks and queue operations |
| Memory | First/Best/Worst Fit | O(P·H), P processes and H holes |
| Paging | FIFO / LRU / Optimal | O(R·F) in this simple list-based implementation |
| Deadlock | Banker's safety check | O(P²·R) upper bound for repeated process scans |
| Disk | FCFS / SSTF / SCAN family | O(R log R) or O(R²) depending on selection |
| Sync | Bounded producer-consumer | O(number of items), uses Queue, Semaphore, Lock and Threads |

Complexity is implementation-dependent; these are explanatory bounds for the current code, not benchmark claims.
