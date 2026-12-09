# SVEN pilot

- `notebook/sample.ipynb`: SVEN reference-data experiment.
- `data/sven/data/`: original training and validation Parquet files.
- `results/`: saved pilot runs, CSVs, raw reports and CodeQL databases.

Use the Python kernel from `../.venv`. CyberSecEval and its notebook remain in the parent project.

Moved December 7, 2026. The notebook writes new runs inside this folder. Existing manifests point to the relocated source files. Raw reports, CSVs and dataset bytes were preserved unchanged; historical logs/notebook outputs may refer to the former location. Archived CodeQL databases may retain internal absolute paths; use fresh databases for a new analysis. Existing SARIF reports remain available for reprocessing.
