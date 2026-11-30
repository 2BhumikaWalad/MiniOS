from flask import Flask, render_template, request, jsonify
from algorithms.cpu import schedule
from algorithms.memory import allocate
from algorithms.paging import replace_pages
from algorithms.deadlock import bankers
from algorithms.sync import producer_consumer
from algorithms.processes import simulate_processes

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/cpu")
def cpu_api():
    data = request.get_json(force=True)
    return jsonify(schedule(data.get("algorithm", "FCFS"), data.get("processes", []),
                            int(data.get("quantum", 2))))

@app.post("/api/memory")
def memory_api():
    data = request.get_json(force=True)
    return jsonify(allocate(data.get("algorithm", "First Fit"),
                            int(data.get("memory_size", 100)),
                            data.get("processes", [])))

@app.post("/api/paging")
def paging_api():
    data = request.get_json(force=True)
    return jsonify(replace_pages(data.get("algorithm", "FIFO"),
                                 data.get("references", []),
                                 int(data.get("frames", 3))))

@app.post("/api/deadlock")
def deadlock_api():
    data = request.get_json(force=True)
    return jsonify(bankers(data.get("available", []),
                           data.get("allocation", []),
                           data.get("maximum", [])))

@app.post("/api/sync")
def sync_api():
    data = request.get_json(force=True)
    return jsonify(producer_consumer(int(data.get("capacity", 3)),
                                     data.get("items", [1, 2, 3, 4, 5])))

@app.post("/api/processes")
def processes_api():
    data = request.get_json(force=True)
    return jsonify(simulate_processes(data.get("processes", [])))

if __name__ == "__main__":
    app.run(debug=True)


from algorithms.cpu_advanced import srtf, mlfq
from algorithms.disk import schedule_disk
from algorithms.virtual_memory import simulate_virtual_memory
from algorithms.sync_real import run_bounded_buffer

@app.post("/api/cpu-advanced")
def cpu_advanced_api():
    data=request.get_json(force=True)
    try:
        algorithm=data.get("algorithm","SRTF").upper()
        if algorithm=="SRTF": result=srtf(data.get("processes",[]))
        elif algorithm=="MLFQ": result=mlfq(data.get("processes",[]),data.get("quanta",[2,4,8]))
        else: return jsonify({"error":"Choose SRTF or MLFQ."}),400
        return jsonify(result)
    except (ValueError,TypeError) as e:
        return jsonify({"error":str(e)}),400

@app.post("/api/disk")
def disk_api():
    data=request.get_json(force=True)
    return jsonify(schedule_disk(data.get("algorithm","SSTF"),data.get("requests",[]),
                                 data.get("head",50),data.get("disk_size",200),
                                 data.get("direction","right")))

@app.post("/api/virtual-memory")
def virtual_memory_api():
    data=request.get_json(force=True)
    return jsonify(simulate_virtual_memory(data.get("references",[]),data.get("frames",3),
                     data.get("page_size",4096),data.get("tlb_capacity",4),data.get("algorithm","LRU")))

@app.post("/api/sync-real")
def sync_real_api():
    data=request.get_json(force=True)
    try:
        return jsonify(run_bounded_buffer(data.get("items",[1,2,3,4,5]),
                                          int(data.get("capacity",3))))
    except (ValueError,TypeError) as e:
        return jsonify({"error":str(e)}),400
