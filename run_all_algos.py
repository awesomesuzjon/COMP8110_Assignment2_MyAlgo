import subprocess
import json
from pathlib import Path

# All algorithms you want to compare
algos = ["ATL", "FF", "BF", "FC", "FAFC", "myalgo"]
config_path = "config/sample_config_small.json"
outdir = "results"

print("Running all algorithms and collecting results...\n")

# Step 1: Run each algorithm
for algo in algos:
    cmd = [
        "python", "-m", "src.main",
        "--config", config_path,
        "--algo", algo,
        "--outdir", outdir
    ]
    print(f"Running {algo} ...")
    subprocess.run(cmd, check=True)

# Step 2: Collect results
results = []
for algo in algos:
    outpath = Path(outdir) / f"results_{algo}_{Path(config_path).stem}.json"
    if outpath.exists():
        with open(outpath) as f:
            data = json.load(f)
            # Handle utilisation dict properly
            util_dict = data.get("per_server_util", {})
            utilisation_str = ", ".join(f"{k}:{round(v, 2)}" for k, v in util_dict.items())
            results.append({
                "algo": algo,
                "avg_turnaround": round(data.get("avg_turnaround", 0.0), 2),
                "avg_waiting": round(data.get("avg_waiting", 0.0), 2),
                "makespan": round(data.get("makespan", 0.0), 2),
                "utilisation": utilisation_str,
                "total_cost": round(data.get("total_cost", 0.0), 2)
            })
    else:
        print(f"⚠️ Missing file for {algo}")

# Step 3: Print summary table
print("\n=== Comparison Summary ===")
print(f"{'Algorithm':<10} {'Turnaround':>12} {'Waiting':>10} {'Makespan':>10} {'Utilisation':>20} {'Cost':>10}")
print("-" * 80)
for r in results:
    print(f"{r['algo']:<10} {r['avg_turnaround']:>12} {r['avg_waiting']:>10} {r['makespan']:>10} {r['utilisation']:>20} {r['total_cost']:>10}")

print("\n✅ Done! Check the results table above to see which algorithm performs best.")
