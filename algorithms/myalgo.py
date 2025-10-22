# algorithms/myalgo.py
"""
My custom scheduling algorithm.
Goal: Minimise average turnaround time while keeping utilisation reasonable.
"""

def myalgo_schedule(job, servers):
    """
    Assign job to server that will be available the earliest.
    """
    chosen_server = min(servers, key=lambda s: s.busy_until)
    return chosen_server.id
