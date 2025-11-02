import random

ALGOS = ["myalgo", "FF", "BF", "FC", "FAFC"]

class ServerObj:
    def __init__(self, type_, limit, cores, memory, disk):
        self.type = type_
        self.limit = limit
        self.cores = cores
        self.memory = memory
        self.disk = disk
        self.available_time = 0


def ff_schedule(job, servers):
    server = min(servers, key=lambda s: s.available_time)
    start_time = max(job["arrival"], server.available_time)
    finish_time = start_time + 2
    server.available_time = finish_time
    return servers.index(server), start_time, finish_time


def fc_schedule(job, servers):
    server = min(servers, key=lambda s: s.memory)
    start_time = max(job["arrival"], server.available_time)
    finish_time = start_time + 2
    server.available_time = finish_time
    return servers.index(server), start_time, finish_time


def bf_schedule(job, servers):
    server = max(servers, key=lambda s: s.cores)
    start_time = max(job["arrival"], server.available_time)
    finish_time = start_time + 2
    server.available_time = finish_time
    return servers.index(server), start_time, finish_time


def fafc_schedule(job, servers):
    server = min(servers, key=lambda s: s.disk)
    start_time = max(job["arrival"], server.available_time)
    finish_time = start_time + 2
    server.available_time = finish_time
    return servers.index(server), start_time, finish_time


def myalgo_schedule(job, servers):
    suitable = [s for s in servers if s.cores >= job["core"] and s.memory >= job["memory"] and s.disk >= job["disk"]]
    if not suitable:
        server = random.choice(servers)
    else:
        server = min(suitable, key=lambda s: s.available_time - s.cores * 0.1)
    start_time = max(job["arrival"], server.available_time)
    finish_time = start_time + 1
    server.available_time = finish_time
    return servers.index(server), start_time, finish_time
