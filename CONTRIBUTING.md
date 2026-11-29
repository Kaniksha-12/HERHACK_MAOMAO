# Contributing

## Local checks

Create a virtual environment, install the development requirements, and run the suite:

    python -m pip install -r requirements-dev.txt
    python -m pytest -q

Keep tests deterministic and independent of external services. Add regression coverage when changing event validation, JSONL persistence, or hash-chain verification.

## Security and scope

This repository is a prototype. Do not use it to make operational decisions or process real surveillance data. See `THREAT_MODEL.md` for the known limitations.
