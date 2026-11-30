---
id: "2026-W49-047"
type: "hf-model"
title: "google/gemma-4 系 派生量子化配布ウェーブ (Tenet / gemma4-h3 / Austriani)"
url: "https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF"
discovered: "2026-11-30"
published: "2026-11-20"
base_model: "google/gemma-4"
models: [google/gemma-4]
architectures: [transformer, moe]
methods: [GGUF]
tech: [weight-only]
priority: "high"
sources: [hf-models]
status: "new"
related: []
---

## 日本語要約

**mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF** が DL **6,651** で先頭、他に Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF (1,041)、tuanlai001/gemma4-12b-h3-pe-heretic (4,180)、Austriani/Gemma-4-Irrlicht-Untied-26B-A4B-ik_llama.cpp (1,644)、mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2 (709)、Xylolabs/gemma-4-31B-GGUF (1,020) 等。**gemma-4 (focus) の fine-tuned/merged + 量子化配布が 30 本以上** に拡大。

## 量子化仕様

- ベースモデル: google/gemma-4-26B-A4B (MoE), google/gemma-4-12B, google/gemma-4-31B
- 代表 fine-tune: Tenet 系 (unslop variants), gemma4-h3-pe-heretic 系, Austriani Irrlicht-Untied
- 量子化手法: 大半 GGUF (llama.cpp)、一部 ik_llama.cpp
- 配布 size: 26B-A4B が中心、12B / 31B も

## 注目度コメント

**強推し**。**focus model = google/gemma-4**。W46 ModelOpt 0.48.0 の `google/gemma-4-26B-A4B-it` NVFP4 alias に続き、本週は **community の fine-tune 配布の GGUF 量子化が主流**。llama.cpp b12845 の "gemma-4 NVFP4 experts CPU fallback" で混載実行の実運用が現実的に。
