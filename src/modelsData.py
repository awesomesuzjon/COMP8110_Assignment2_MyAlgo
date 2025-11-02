# src/models.py

class Job:
    def __init__(self, job_id, arrival, duration, cpu):
        self.id = job_id
        self.arrival_time = arrival
        self.duration = duration
        self.cpu = cpu
        self.start = None
        self.finish = None

    @classmethod
    def from_dict(cls, d):
        return cls(
            job_id=d.get("id"),
            arrival=d.get("arrival", d.get("arrival_time", 0)),
            duration=d.get("duration", 1),
            cpu=d.get("cpu", d.get("required_cores", 1))
        )


class Server:
    def __init__(self, server_id, cpu_capacity, cost_per_time, speed=1.0):
        self.id = server_id
        self.cpu_capacity = cpu_capacity
        self.cost_per_time = cost_per_time
        self.speed = speed
        self.busy_until = 0
        self.total_busy_time = 0

    def assign_job(self, job, start, finish):
        self.busy_until = finish
        self.total_busy_time += (finish - start)
