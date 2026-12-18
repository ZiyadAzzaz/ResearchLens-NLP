# QASPER data and attribution

Source: AllenAI QASPER v0.3, linked by the [official Hugging Face loader](https://huggingface.co/datasets/allenai/qasper/blob/main/qasper.py). Dataset attribution: Dasigi, Lo, Beltagy, Cohan, Smith and Gardner (NAACL 2021), CC BY 4.0.

`raw/qasper/` preserves both original archives and the three original JSON files. The archive evaluator and README are retained under `official/`. `processed/` contains split-preserving JSONL and disposable FAISS indexes. `samples/five_real_records.json` provides inspectable real examples. `samples/comparison_cases.json` records separately curated comparison cases and source facts.

Actual counts, schema audit, missing records, SHA-256 archive hashes and overlap checks are in `outputs/metrics/dataset_audit.json`. Train, validation and test papers are never mixed. Human answers/evidence are not supplied to the generator; only paper text is indexed.

Rebuild: `python -m scripts.prepare --data-only` from the project root with NLP activated. Do not substitute another dataset or claim these project metrics are official QASPER scores. Uploaded PDFs remain local to the app session; any persistent trace includes the selected evidence, so share traces only for papers you intend to include.
