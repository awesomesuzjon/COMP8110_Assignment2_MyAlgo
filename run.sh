#!/bin/bash
python -m src.main --config "$1" --algo "${2:-myalgo}" --outdir "${3:-results}"
