# MiniOS interview preparation

## Explain the project
MiniOS is an educational operating-system resource-management simulator. It exposes CPU scheduling, memory allocation, page replacement, TLB behavior, deadlock safety, disk scheduling, process states and synchronization through a Flask API and browser dashboard. Algorithms are implemented in separate Python modules and tested independently.

## Questions to prepare
1. **What is a process?** A program in execution, with state and resources.
2. **What is context switching?** Saving one execution context and restoring another so the CPU can switch tasks.
3. **Preemptive vs non-preemptive scheduling?** Preemptive scheduling can interrupt a running task; non-preemptive scheduling lets it keep the CPU until it blocks or finishes.
4. **What is turnaround time?** Completion time minus arrival time.
5. **What is waiting time?** Turnaround time minus CPU burst time in the single-burst model used here.
6. **What is response time?** First CPU start minus arrival time.
7. **What is starvation?** A process waits indefinitely because other work is repeatedly favored.
8. **What is MLFQ?** A scheduler with multiple priority queues and different time quanta; jobs may move between queues according to policy.
9. **What is internal vs external fragmentation?** Internal fragmentation is wasted space inside allocated blocks; external fragmentation is free space split into separate holes.
10. **What is a page fault?** A referenced virtual page is not currently resident in the modeled physical frames.
11. **What is a TLB?** A cache of recent virtual-to-physical page translations.
12. **FIFO vs LRU?** FIFO evicts the oldest loaded page; LRU evicts the page least recently used.
13. **What is a safe state?** A state where some ordering of processes can finish with the available resources plus resources released by earlier completed processes.
14. **What does Banker's Algorithm do?** It checks whether granting/maintaining an allocation leaves the system in a safe state.
15. **What is a semaphore?** A synchronization primitive used to control access to a limited number of resources.
16. **Why use a lock?** To protect shared state from concurrent modification.
17. **What is a race condition?** A result that depends on unpredictable timing/interleaving of concurrent operations.
18. **What is disk scheduling?** Choosing the order of pending disk requests to reduce head movement or improve service behavior.
19. **Why separate algorithms from Flask routes?** Separation improves testability, reuse and maintainability.
20. **Is this a real operating system?** No. It is a user-space simulator of selected OS concepts; it does not boot or control hardware.

## Honest limitations to discuss
- CPU model is single-core and process model uses one CPU burst per job.
- MLFQ uses fixed queue quanta and a simplified demotion policy; no aging/boosting configuration yet.
- Memory allocator models a single initial free region and no deallocation/coalescing.
- TLB/page-table behavior is a simplified teaching model, not hardware address translation.
- Deadlock module performs a Banker's safety check, not full kernel-level deadlock recovery.
- Producer-consumer is a real two-thread Python demonstration, but Python's GIL/runtime influence scheduling.
- Disk algorithms model cylinder head movement, not physical disk latency.

## Resume bullet (only after you run and validate it)
**MiniOS – Interactive Operating System Resource Management Simulator**  
Python, Flask, JavaScript, HTML/CSS, Pytest
- Implemented CPU scheduling simulations including FCFS, SJF, Round Robin, Priority, SRTF and a simplified MLFQ, reporting waiting, turnaround and response-time metrics.
- Built memory allocation, page replacement/TLB, Banker's safety-check and disk scheduling modules with interactive visualizations.
- Demonstrated bounded-buffer synchronization using Python threads, semaphores, locks and a thread-safe queue; added automated tests for core algorithms.
