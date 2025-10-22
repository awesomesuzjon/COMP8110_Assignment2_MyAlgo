# src/metrics.py


from typing import List, Dict
from src.models import Job, Server

# src/metrics.py

def compute_metrics(jobs, servers, assignments):
    n = len(jobs)
    avg_turnaround = sum(j.finish - j.arrival_time for j in jobs) / n
    avg_waiting = sum(j.start - j.arrival_time for j in jobs) / n
    makespan = max(j.finish for j in jobs)
    utilisation = {s.id: s.total_busy_time / makespan for s in servers}
    total_cost = sum(s.total_busy_time * s.cost_per_time for s in servers)

    return {
        "num_jobs": n,
        "avg_turnaround": avg_turnaround,
        "avg_waiting": avg_waiting,
        "makespan": makespan,
        "utilisation": utilisation,
        "total_cost": total_cost
    }
