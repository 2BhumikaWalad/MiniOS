# MiniOS architecture

```text
Browser UI (HTML/CSS/JavaScript)
          |
          | JSON over HTTP
          v
Flask API (app.py)
          |
          +-- CPU scheduling modules
          +-- Memory allocation module
          +-- Virtual memory / TLB module
          +-- Deadlock safety module
          +-- Disk scheduling module
          +-- Thread synchronization module
          +-- Process-state model
          |
          v
JSON results rendered as timelines, tables and frame maps
```

## Design principles
- Each algorithm lives in a focused Python module independent of Flask.
- Flask routes validate/normalize request boundaries and return JSON.
- The UI visualizes algorithm outputs; it does not implement the algorithms.
- Tests target algorithm functions directly so they can run without a browser.

## Simulation boundary
MiniOS models OS concepts in user space. It does not implement a kernel, hardware interrupt handling, actual virtual address translation, kernel scheduling, or real disk I/O. The virtual-memory TLB is a simplified educational cache model. The thread module does use real Python threads and synchronization primitives, but Python's runtime and GIL affect execution semantics.
