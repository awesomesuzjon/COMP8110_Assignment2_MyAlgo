# Makefile
.PHONY: run autorun

run:
	python -m src.main --config config/sample_config_small.json --algo myalgo --outdir results

autorun:
	bash autorun.sh

run-all-algo:
            python run_all_algos.py
