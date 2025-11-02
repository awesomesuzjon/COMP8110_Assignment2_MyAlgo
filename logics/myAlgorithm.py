import random

def myalgo(jobs, servers):
    random.shuffle(jobs)
    jobs_sorted = sorted(jobs, key=lambda job: job.expected_runtime)

    for srv in servers:
        if not hasattr(srv, 'jobs'):
            srv.jobs = []
        if not hasattr(srv, 'current_load'):
            srv.current_load = 0

    for jb in jobs_sorted:
        best_server = min(servers, key=lambda s: s.current_load)
        best_server.jobs.append(jb)
        best_server.current_load += jb.expected_runtime

    assignments = {srv.id: srv.jobs for srv in servers}
    return assignments
