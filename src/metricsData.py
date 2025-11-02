# src/metrics.py
from typing import List, Dict
from src.modelsData import Job, Server

def compute_metrics(jobs: List[Job], servers: List[Server], assignments: List[Dict]):
    n = len(jobs)
    if n == 0:
        return {}

    # Average Turnaround Time
    avg_turnaround = sum(j.finish - j.arrival_time for j in jobs) / n
    # Average Waiting Time
    avg_waiting = sum(j.start - j.arrival_time for j in jobs) / n
    # Makespan
    makespan = max(j.finish for j in jobs)
    # Resource Utilisation per server
    utilisation = {s.id: (s.total_busy_time / makespan * 100 if makespan else 0) for s in servers}
    # Total Rental Cost
    total_cost = sum(s.total_busy_time * s.cost_per_time for s in servers)

    return {
        "num_jobs": n,
        "avg_turnaround": avg_turnaround,
        "avg_waiting": avg_waiting,
        "makespan": makespan,
        "utilisation": utilisation,
        "total_cost": total_cost
    }
