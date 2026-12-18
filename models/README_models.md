# Local pretrained model assets

- `minilm/`: sentence-transformers/all-MiniLM-L6-v2; six-layer contextual encoder, 384-dimensional normalized vectors, 256-wordpiece maximum input.
- `qwen/`: Qwen/Qwen2.5-0.5B-Instruct; a pretrained instruction-tuned causal transformer used for evidence-conditioned generation.

Both model cards declare Apache-2.0. Original cards, configuration and tokenizers are included alongside weights. Exact repository revisions, byte sizes and SHA-256 values are in `manifest.json`. No project fine-tuning is claimed.

Rebuild using `python -m scripts.download_models`. The application uses these local folders and does not contact an inference API. On this computer, PyTorch is CPU-only. Qwen is loaded from safetensor bytes rather than the memory-mapped conversion path, which stalled/crashed on Windows; parameters are assigned to an empty model while nonpersistent positional buffers are initialized normally.
