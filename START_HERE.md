# Start here

Use **[README.md](README.md)** as the main project entry point.

To understand the whole project and prepare for discussion, follow **[PROJECT_STUDY_MAP.md](PROJECT_STUDY_MAP.md)** in order.

To understand the whole project and prepare for discussion, follow **[PROJECT_STUDY_MAP.md](PROJECT_STUDY_MAP.md)** in order.

If you received the small ZIP, read **[COMPACT_SUBMISSION_README.md](COMPACT_SUBMISSION_README.md)** first. It includes first-time data/model download instructions.

For the final submission, read **[SUBMISSION_README.md](SUBMISSION_README.md)**. The generated `FINAL_SUBMISSION/` folder contains the clearly named full ZIP and direct notebook/video copies.

| Next step | Open |
|---|---|
| Follow the immediate run and discussion steps | [What to do now](docs/discussion/WHAT_TO_DO_NOW.md) |
| Review the academic project | [Executed notebook](ResearchLens_Final.ipynb) |
| Read in a browser | [HTML notebook](reports/ResearchLens_Final.html) |
| Find the right document | [Documentation index](docs/README.md) |
| Submit and present to the professor | [Final checklist](docs/submission/FINAL_CHECKLIST_AND_PRESENTATION.md) |
| Understand every implementation step | [Project walkthrough](docs/project/PROJECT_WALKTHROUGH.md) |
| Work with teammates | [Contributing](CONTRIBUTING.md) |

From this prepared project folder:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
. .\scripts\environment.ps1
.\launch.ps1 -WarmModels
```

Wait for the local URL, then open `http://localhost:8501`. NLP code is in `src/`; the interface is `app/streamlit_app.py`. Select `.envs/NLP/python.exe` to execute the notebook.

[Delivery status](reports/DELIVERY_STATUS.md) records observed checks. Reference PDFs are in `docs/references/`; dependency variants are in `requirements/`. Generated files remain in the documented data/model/output folders.
