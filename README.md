# MiniOS – Research Edition
### Interactive Operating-System Resource Management & Simulation Platform

MiniOS is a Python-based educational systems project. It models selected operating-system algorithms and concurrency concepts through a browser dashboard and Flask JSON API.

## What's included

### Core modules
- CPU scheduling: FCFS, non-preemptive SJF, non-preemptive Priority, Round Robin.
- Contiguous memory allocation: First Fit, Best Fit, Worst Fit.
- Page replacement: FIFO, LRU, Optimal.
- Deadlock safety: Banker's Algorithm.
- Process lifecycle state validation.
- Introductory bounded-buffer walkthrough.

### Advanced modules
- Preemptive Shortest Remaining Time First (SRTF).
- Simplified Multilevel Feedback Queue (MLFQ).
- Disk scheduling: FCFS, SSTF, SCAN, C-SCAN, LOOK.
- Simplified page-table and TLB model with FIFO/LRU replacement.
- Real producer-consumer threads using Python `Queue`, `Semaphore`, `Lock` and `Thread`.

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Run tests
```bash
pytest -q
```

## API routes
- `POST /api/cpu`
- `POST /api/cpu-advanced`
- `POST /api/memory`
- `POST /api/paging`
- `POST /api/virtual-memory`
- `POST /api/deadlock`
- `POST /api/disk`
- `POST /api/sync`
- `POST /api/sync-real`
- `POST /api/processes`

## Project structure
```text
MiniOS_Research_Edition/
├── app.py
├── algorithms/
├── templates/
├── static/
├── tests/
└── docs/
```

## Important: what this project is—and is not
MiniOS is a simulator, **not a real operating system kernel**. It does not boot, control hardware, handle interrupts, or schedule actual OS processes. The virtual memory and TLB components are simplified educational models. The producer-consumer module uses actual Python threads and synchronization primitives; the other modules simulate OS policies in user space.

Some policies are intentionally simplified: SJF and Priority are non-preemptive; MLFQ uses fixed quanta and simplified demotion; memory allocation currently has no free/coalesce operation; the page-table/TLB model is not hardware address translation. See `docs/INTERVIEW_PREP.md` and `docs/ALGORITHMS.md`.

## Suggested next engineering milestones
1. Add preemptive priority scheduling and configurable MLFQ aging/boosting.
2. Add memory deallocation, hole splitting/coalescing and external-fragmentation metrics.
3. Add input schemas and stronger validation for all API routes.
4. Persist experiment runs in SQLite and support exportable benchmark reports.
5. Add CI (GitHub Actions), coverage reporting and deployment configuration.
6. Add reproducible workload datasets and compare algorithm results.

## Resume guidance
Use the resume bullets in `docs/INTERVIEW_PREP.md` only after installing dependencies, running the app, checking each module, and passing the test suite. Do not describe MiniOS as a kernel or claim hardware-level memory management.
[MiniOS – Operating System Simulator](https://github.com/2BhumikaWalad/MiniOS)
