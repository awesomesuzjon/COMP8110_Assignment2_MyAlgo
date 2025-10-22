# src/main.py
import argparse
import json
from pathlib import Path

from src.simulator import Simulator
from src.utils import load_config
from algorithms.algorithms import get_algorithm  # gets any registered algo


def save_results(results: dict, path: Path):
    """
    Save simulation results as a JSON file.
    """
    with open(path, "w") as f:
        json.dump(results, f, indent=4)


def parse_args():
    parser = argparse.ArgumentParser(description="Run scheduling simulator")
    parser.add_argument(
        "--config",
        required=False,
        default="../config/sample_config_small.json",
        help="Path to config JSON file",
    )
    parser.add_argument(
        "--algo",
        required=False,
        default="myalgo",
        help="Algorithm name",
    )
    parser.add_argument(
        "--outdir",
        required=False,
        default="../results",
        help="Output directory",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    cfg_path = Path(args.config)
    config = load_config(cfg_path)

    # get algorithm function
    try:
        algo_fn = get_algorithm(args.algo)
        algo_name = args.algo
    except ValueError as e:
        print(e)
        return

    # initialize simulator
    sim = Simulator(config, algo_name=algo_name, algo_fn=algo_fn)

    # run simulation
    results = sim.run()

    # ensure output directory exists
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / f"results_{args.algo}_{cfg_path.stem}.json"

    # save results
    save_results(results, outpath)

    print(f"Simulation finished. Results saved to {outpath}")


if __name__ == "__main__":
    main()
