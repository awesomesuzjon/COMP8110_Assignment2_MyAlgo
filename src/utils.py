# src/utils.py
import json
from pathlib import Path

def load_config(path):
    p = Path(path)
    if not p.exists():
        print(f"Config {p} not found - using default generated config.")
        return default_config()
    try:
        with open(p, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Failed to load config {p}: {e}")
        return default_config()

def save_results(results, outpath):
    p = Path(outpath)
    with open(p, "w") as f:
        json.dump(results, f, indent=2)

def default_config():
    return {
        "servers": [
            {"id": 0, "speed": 1.0, "cost": 0.1},
            {"id": 1, "speed": 2.0, "cost": 0.15},
            {"id": 2, "speed": 3.0, "cost": 0.2}
        ],
        "jobs": [
            {"id": i, "arrival": float(i), "length": 5.0 + (i % 3)} for i in range(10)
        ]
    }
