# ResearchLens demonstration: 5–7 minutes

This file is the narration/recording guide. The actual silent recording, when completed, is `demo/ResearchLens_Demo.webm`, with chapter timestamps in `demo/RECORDING_MANIFEST.json`. Check the generated audit and play the video; this guide alone is not proof that recording finished. The team can add all three students' narration using the plan below.

The delivered mode is a **condensed walkthrough assembled from screenshots of real completed browser interactions**, with explanatory captions and inference waits omitted. It is explicitly labeled on screen and in the manifest; it is not continuous screen capture and its playback time is not an inference-speed measurement. Continuous video capture caused severe memory pressure on this laptop. No answers or scores are mocked. The separate live UI checks record actual observed QA latency.

| Time | Screen and action | What to say |
|---|---|---|
| 0:00–0:35 | Open ResearchLens and show library | ResearchLens answers research-paper questions with visible evidence. Our technical work is ingestion, representations, retrieval, evidence checks, RAG and agent orchestration. |
| 0:35–1:35 | Select the first QASPER training paper; choose “What is the seed lexicon?” | The benchmark contains actual paper text, human answers and evidence. Submit and wait for local generation. Mention CPU latency honestly. |
| 1:35–2:15 | Expand cited passages | Show title, section, chunk ID and original paragraph IDs. Explain why QASPER has no page number and why we do not invent one. |
| 2:15–2:50 | Upload one of the provided text PDFs; ask for a section/page summary | This exercises actual PDF extraction. Scanned pages need OCR and are not supported. |
| 2:50–3:45 | Select the first two training papers; compare | Show per-paper methodology, dataset and evaluation sources. Different tasks or metrics cannot establish a universal “better paper.” |
| 3:45–4:35 | Expand agent trace | Show plan, real retrieval calls, verification decisions and citation check. Explain one retry **per subtask**, not an unlimited loop. |
| 4:35–5:15 | Ask an unrelated question, e.g. telescope mirror diameter | Show insufficient evidence or inspect why a heuristic failed. Use the saved controlled abstention trace if needed, clearly identified as a test. |
| 5:15–6:15 | Open Measured results and notebook | Show actual test sample size, retrieval chart, answer F1 and agent ablation. Discuss a failure case rather than hiding it. |
| 6:15–6:50 | Show modular code and tests | Each student explains one component and one cross-component relationship. Mention limitations: small model, heuristic verification, English NLP domain and text-only figures. |

Before recording, warm up the local model and rehearse examples. Do not edit the recording to imply faster inference or stronger evaluation than observed. WebM is the automated recorder's native format; an MP4 copy can be made for compatibility. Play the actual video once before submission. Real CPU latency may make the unedited recording longer than this suggested narration schedule.

## Automated recording on this Windows setup

The recorder uses installed Chrome at `C:/Program Files/Google/Chrome/Application/chrome.exe`. Change that explicit path in the recorder if Chrome is elsewhere. It records genuine app interactions and adds explanatory captions; it does not replace inference with saved/mock answers.

```powershell
. .\scripts\environment.ps1
& $NlpPython -m pip install -r requirements-dev.txt
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path $ProjectRoot 'cache\playwright'
& $NlpPython -m playwright install ffmpeg
# In a separate terminal: .\launch.ps1 -WarmModels
# Wait for Models ready and the local URL, then:
& $NlpPython -m demo.record_demo --condensed
& $NlpPython -m scripts.check_video
```

The recording manifest stores actual chapter timestamps. `check_video` decodes the full file and extracts QA/comparison/results frames for review. Raw or failed attempts under `demo/recordings/` are excluded from the submission archive.

Omit `--condensed` to attempt continuous capture on a machine with sufficient resources. In condensed mode, chapter timestamps describe the assembled playback; captured PNGs are retained under `demo/stills/`, and `capture_elapsed_seconds` records capture/encoding wall time. Add your own narration and review the full video before submission.
