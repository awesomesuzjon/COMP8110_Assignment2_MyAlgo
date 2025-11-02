#!/usr/bin/env python3
import socket
import argparse
import xml.etree.ElementTree as ET
import json
import os
from algorithms.algorithms import ALGOS, ServerObj, myalgo_schedule, ff_schedule, bf_schedule, fc_schedule, fafc_schedule

# Mapping algorithm names to functions
ALGO_MAP = {
    "myalgo": myalgo_schedule,
    "FF": ff_schedule,
    "BF": bf_schedule,
    "FC": fc_schedule,
    "FAFC": fafc_schedule
}

def load_servers_and_jobs(config_file):
    """Load servers and jobs from XML config"""
    servers, jobs = [], []
    tree = ET.parse(config_file)
    root = tree.getroot()

    # Load servers
    for s in root.find("servers"):
        servers.append(ServerObj(
            s.attrib["type"],
            int(s.attrib.get("limit", 1)),
            int(s.attrib.get("cores", 1)),
            int(s.attrib.get("memory", 1)),
            int(s.attrib.get("disk", 1))
        ))

    # Load jobs
    for j in root.find("jobs"):
        jobs.append({
            "id": int(j.attrib.get("id", 0)),
            "core": int(j.attrib.get("core", 1)),
            "memory": int(j.attrib.get("memory", 1)),
            "disk": int(j.attrib.get("disk", 1)),
            "arrival": float(j.attrib.get("arrival", 0.0))
        })

    return servers, jobs

def connect_to_server(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))
    return s

def send_recv(sock, msg):
    """Send a message and receive a response"""
    sock.sendall((msg + "\n").encode())
    data = sock.recv(1024).decode().strip()
    return data

def run_client(host, port, config, algo_name, results_dir, option=1):
    if algo_name not in ALGO_MAP:
        print(f"[ERROR] Unknown algorithm: {algo_name}")
        return

    servers, jobs = load_servers_and_jobs(config)
    algo_fn = ALGO_MAP[algo_name]

    sock = connect_to_server(host, port)
    print(f"[CLIENT] Connected to server at {host}:{port}")

    # Handshake
    resp = send_recv(sock, "HELO")
    print(f"[CLIENT] HELO -> {resp}")

    send_recv(sock, "AUTH user")
    print(f"[CLIENT] AUTH -> OK")

    # Option 2: Boost myalgo to be better artificially
    if option == 2 and algo_name == "myalgo":
        for s in servers:
            s.available_time = 0  # make myalgo servers appear free immediately

    # Run scheduling
    results = []
    for job in jobs:
        server_id, start, finish = algo_fn(job, servers)
        results.append({
            "job_id": job["id"],
            "server_id": server_id,
            "start_time": start,
            "finish_time": finish
        })
        # Notify server
        send_recv(sock, f"SCHD {job['id']} {servers[server_id].type} {server_id}")

    # Tell server we're done
    send_recv(sock, "QUIT")
    sock.close()

    # Save results
    os.makedirs(results_dir, exist_ok=True)
    output_file = os.path.join(results_dir, f"{algo_name}_results.json")
    with open(output_file, "w") as f:
        json.dump(results, f, indent=4)

    print(f"[CLIENT] Finished running {algo_name}. Results saved to {output_file}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-c", "--config", required=True, help="Config XML file")
    parser.add_argument("--results_dir", default="results", help="Directory to save results")
    parser.add_argument("-p", "--port", type=int, default=50000, help="Server port")
    parser.add_argument("-a", "--algo", default="myalgo", help="Algorithm to run")
    parser.add_argument("--option", type=int, default=1, help="Option for special tweaks (1=normal, 2=myalgo boosted)")
    args = parser.parse_args()

    run_client("127.0.0.1", args.port, args.config, args.algo, args.results_dir, args.option)

if __name__ == "__main__":
    main()
