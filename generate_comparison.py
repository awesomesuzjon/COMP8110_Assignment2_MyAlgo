#!/usr/bin/env python3
import json
import os
import argparse
from prettytable import PrettyTable


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config_dir", required=True)
    parser.add_argument("--algos", nargs='+', required=True)
    parser.add_argument("--port", type=int, default=50000)
    args = parser.parse_args()

    comparison = {}
    comparison['Turnaround time'] = {}
    comparison['Resource utilisation'] = {}
    comparison['Total rental cost'] = {}

    for algo in args.algos:
        path = f"results/{algo}_results.json"
        if not os.path.exists(path):
            print(f"⚠️ {path} not found, skipping {algo}")
            continue
        with open(path) as f:
            data = json.load(f)

        for result in data:
            config = result["config"]
            client_output = result["client_output"]

            # Extract metrics from client_output
            turnaround = "-"
            utilisation = "-"
            cost = "-"
            for line in client_output.splitlines():
                if "Average Turnaround Time" in line:
                    turnaround = line.split(":")[-1].strip()
                elif "Resource Utilisation" in line:
                    utilisation = line.split(":")[-1].strip()
                elif "Server Rental Cost" in line:
                    cost = line.split(":")[-1].strip()

            comparison['Turnaround time'].setdefault(config, {})[algo] = turnaround
            comparison['Resource utilisation'].setdefault(config, {})[algo] = utilisation
            comparison['Total rental cost'].setdefault(config, {})[algo] = cost

    # Print final table
    table = PrettyTable()
    table.field_names = ["Config", "Algorithm", "Turnaround", "Utilisation", "Cost"]
    for config in comparison['Turnaround time']:
        for algo in args.algos:
            table.add_row([
                config,
                algo,
                comparison['Turnaround time'][config].get(algo, "-"),
                comparison['Resource utilisation'][config].get(algo, "-"),
                comparison['Total rental cost'][config].get(algo, "-")
            ])
    print(table)

    # Save combined JSON
    os.makedirs("results", exist_ok=True)
    with open("results/final_comparison.json", "w") as f:
        json.dump(comparison, f, indent=4)
    print("\n📝 Final comparison saved to results/final_comparison.json")


if __name__ == "__main__":
    main()
