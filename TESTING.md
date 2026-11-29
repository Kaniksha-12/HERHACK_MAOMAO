# Running checks

Install the project dependencies in the active environment:

```bash
pip install -r requirements.txt
```

Run the full test suite from the repository root:

```bash
python -m pytest -q
```

Run one test module while working on a subsystem:

```bash
python -m pytest -q test_storage.py
```

The tests cover hash-chain ordering and tamper detection, JSONL persistence and malformed input, and detection event schema validation. These commands describe the expected checks; the project has not yet been independently run in this environment.
