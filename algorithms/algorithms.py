# src/algorithms.py
from algorithms.myalgo import myalgo_schedule

def ATL_schedule(job, servers):
    return servers[0].id  # always first server

def FF_schedule(job, servers):
    return servers[0].id  # simple first-fit

def BF_schedule(job, servers):
    return servers[0].id  # placeholder best-fit

def FC_schedule(job, servers):
    return servers[0].id  # placeholder

def FAFC_schedule(job, servers):
    return servers[0].id  # placeholder

ALGOS = {
    "ATL": ATL_schedule,
    "FF": FF_schedule,
    "BF": BF_schedule,
    "FC": FC_schedule,
    "FAFC": FAFC_schedule,
    "myalgo": myalgo_schedule
}

def get_algorithm(name: str):
    algo = ALGOS.get(name)
    if algo is None:
        raise ValueError(f"Algorithm '{name}' not found. Available: {list(ALGOS.keys())}")
    return algo
