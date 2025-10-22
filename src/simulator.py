# src/simulator.py
from typing import Dict, List
from src.models import Job, Server
from src.metrics import compute_metrics

class Simulator:
    def __init__(self, config: Dict, algo_name: str = "myalgo", algo_fn=None):
        self.config = config
        self.algo_name = algo_name
        self.algo_fn = algo_fn

        self.jobs = [Job.from_dict(d) for d in config.get("jobs", [])]
        self.servers = [Server(d["id"], d["cpu_capacity"], d["cost_per_time"]) for d in config.get("servers", [])]

        if not self.jobs:
            # fallback default jobs
            self.jobs = [Job(i, arrival=float(i), duration=5.0 + (i % 3), cpu=1) for i in range(10)]
        if not self.servers:
            # fallback default servers
            self.servers = [Server(i, cpu_capacity=4, cost_per_time=0.1*(i+1)) for i in range(3)]

    def run(self):
        self.jobs.sort(key=lambda j: j.arrival_time)
        assignments = []

        for job in self.jobs:
            if self.algo_fn is None:
                sid = self.servers[0].id
            else:
                sid = self.algo_fn(job, self.servers)

            server = next((s for s in self.servers if s.id == sid), self.servers[0])
            start = max(server.busy_until, job.arrival_time)
            duration = job.duration / server.speed
            finish = start + duration

            server.assign_job(job, start, finish)
            job.start = start
            job.finish = finish

            assignments.append({"job_id": job.id, "server_id": server.id, "start": start, "finish": finish})

        results = compute_metrics(self.jobs, self.servers, assignments)
        results["assignments"] = assignments
        results["algo"] = self.algo_name
        return results
