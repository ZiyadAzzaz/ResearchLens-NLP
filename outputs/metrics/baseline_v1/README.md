# Preserved initial test run

These are unchanged artifacts from the first seed-42, 60-question test run (50 QA, 12 paired ablations). Its zero-shot system instruction asked for citation labels, but the small generator usually omitted them; 70% of displayed answers therefore used the explicitly marked evidence-excerpt fallback. Exact raw outputs are retained in `qa_predictions.json`.

After observing this formatting failure, a synthetic worked example was checked on training/validation questions and did not resolve missing labels. The final policy therefore makes context attribution software-owned: an uncited model answer is accompanied by an explicit **Retrieved context** list, which identifies supplied passages and does not claim sentence-level entailment. Unknown model-generated citation IDs still trigger exact-excerpt fallback. QA scoring uses the answer body rather than this metadata footer. Final reporting uses a new seed-43 sample with **all 60 original question IDs excluded**, to keep the later reporting questions disjoint from the inspected first sample.

This is an engineering iteration, not a claim of paired benchmark improvement. The two test samples differ. The earlier scores remain inspectable and are not silently replaced or described as untouched test data. No model weights are fine-tuned.
