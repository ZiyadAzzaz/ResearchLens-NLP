# Project tools

Run from the project root after `. .\scripts\environment.ps1`. Invoke Python tools as `& $NlpPython -m scripts.NAME`.

| Task | Tool |
|---|---|
| Fresh setup / environment | `scripts/setup.ps1`, `scripts/environment.ps1` |
| Start interface | `launch.ps1 -WarmModels` → `scripts.serve` |
| Official data and pinned models | `scripts.prepare` (`--data-only` / `--models-only`); alternate `scripts.download_models` |
| Model-free repository integrity | `scripts.check_repository` |
| Unit / real-model tests | `python -m pytest tests/test_core.py -q` / `python -m pytest -q` using the project interpreter |
| Browser navigation/PDF checks | `scripts.check_web`, with the app running |
| Completed real-model browser task | `scripts.check_live`, with the app running |
| Experiments | `scripts.evaluate`, `scripts.evaluate_comparison`; preserve saved results before rerunning |
| Report / notebook | `scripts.build_report`; `scripts.build_notebook --execute` |
| Refresh listings only | `scripts.build_notebook --refresh-source-appendix` |
| Local audit / status | `scripts.verify_submission`, `scripts.write_status` |
| Full / smaller ZIP | `scripts.package_submission --include-models` / `scripts.package_submission` |
| Compact academic ZIP (data/models downloaded on setup) | `scripts.package_submission --compact` writes `FINAL_SUBMISSION/ResearchLens_Compact_Submission.zip` |
| Named final student delivery | `scripts.finalize_submission` after rebuilding the full ZIP; writes `FINAL_SUBMISSION/` |
| Original course inputs | `scripts.read_criteria` |
| Generation development check | `scripts.check_generation` |
| Condensed capture / assembly | `python -m demo.record_demo --condensed` / `--assemble-only` |
| Video decoding/review frames | `scripts.check_video` |

Final evaluation command (expensive; read the protocol and preserve existing outputs first):

```powershell
& $NlpPython -m scripts.evaluate --sample-size 60 --qa-size 50 --ablation-size 12 --seed 43 --exclude-manifest outputs/metrics/baseline_v1/experiment_manifest.json
```

After relevant checks and notebook execution:

```powershell
& $NlpPython -m scripts.check_repository
& $NlpPython -m scripts.build_report
& $NlpPython -m scripts.verify_submission
& $NlpPython -m scripts.write_status
& $NlpPython -m scripts.package_submission --include-models
& $NlpPython -m scripts.package_submission
```

The packager checks content, CRC and SHA-256; it does not publish or upload. Use the [final checklist](../docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) for submission responsibilities.
