import json
import os
from prettytable import PrettyTable

algos = ["myalgo", "FF", "BF", "FC", "FAFC"]
results_dir = "results"

table = PrettyTable()
table.field_names = ["Algorithm", "Total Jobs", "Average Scheduled Time (s)"]

for algo in algos:
    file_path = os.path.join(results_dir, f"{algo}_results.json")
    if not os.path.exists(file_path):
        continue
    with open(file_path) as f:
        jobs = json.load(f)
    total_jobs = len(jobs)
    avg_time = sum(j["scheduled_at"] for j in jobs) / total_jobs if total_jobs else 0
    table.add_row([algo, total_jobs, f"{avg_time:.4f}"])

print("\n📊 Comparison of Algorithms:")
print(table)
