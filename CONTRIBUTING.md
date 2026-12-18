# Working on ResearchLens

Read the [README](README.md), [walkthrough](docs/project/PROJECT_WALKTHROUGH.md) and [handoff prompt](docs/handoff/TEAMMATE_CONTINUATION_PROMPT.md) before editing. Preserve experiment artifacts and distinguish software checks from answer quality.

## Setup and organization

Follow README setup. Preserve your own edits before `git pull --ff-only`, then use a focused branch such as `fix/pdf-extraction`. Public access permits cloning; pushing requires collaborator permission.

Keep NLP implementation in `src/`, UI in `app/`, tools in `scripts/`, purpose-specific guidance in `docs/`, generated evidence in `outputs/`, and reports in `reports/`. Keep the final notebook at the root. Do not commit environments, caches, downloaded weights, raw corpus downloads or ZIPs.

## Verify changes

```powershell
. .\scripts\environment.ps1
& $NlpPython -m scripts.check_repository
& $NlpPython -m pytest tests/test_core.py -q
```

For runtime changes, also run `& $NlpPython -m pytest -q` with prepared data/models. For UI changes, run the app and `& $NlpPython -m scripts.check_web`. Passing tests does not establish model answer accuracy.

The `.py` files are executable sources of truth. Refresh notebook listings after source edits with `& $NlpPython -m scripts.build_notebook --refresh-source-appendix`. This preserves saved outputs but does not test changed behavior. Re-execute with `--execute` when behavior changes. Avoid loading duplicate model copies in a warmed app and notebook on a memory-constrained laptop.

Regenerate the browser reading copy using optional dependencies from `requirements/dev.txt`:

```powershell
& $NlpPython -m nbconvert --to html --embed-images ResearchLens_Final.ipynb --output ResearchLens_Final.html --output-dir reports
```

Develop prediction changes on train/validation, preserve previous results, and document a new evaluation. Do not tune against final test outcomes or assign old scores to a new configuration.

Use the [script index](scripts/README.md) for audit/packaging commands and [final checklist](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) for human obligations. Describe what changed, why, how it was checked and any remaining limitation. Record actual contributions honestly.
