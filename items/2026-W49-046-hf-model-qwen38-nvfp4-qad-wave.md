---
id: "2026-W49-046"
type: "hf-model"
title: "Qwen3.8-27B NVIDIA-NVFP4-QAD 公式/ミラー配布ウェーブ"
url: "https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3"
discovered: "2026-11-30"
published: "2026-11-23"
base_model: "Qwen/Qwen3.8-27B"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: [NVFP4]
tech: [weight-only, low-bit-fp4, qat]
priority: "high"
sources: [hf-models]
status: "new"
related: []
---

## 日本語要約

**wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3** が DL **20,958** でトップ。他に waseigo/Qwen3.8-27B-NVFP4-QAD-MTP-GGUF (3,818 DL)、prithivMLmods/Qwen3.8-27B-NVFP4-QAD-GGUF (679 DL) など **QAD (quantization-aware distillation) NVFP4** の派生が 20 本以上。NVIDIA 公式 QAD recipe の NVFP4 ckpt が Qwen3.8-27B に本格波及。

## 量子化仕様

- ベースモデル: Qwen3.8-27B
- 量子化手法: NVFP4 + QAD (quantization-aware distillation)
- 配布 variant: 素 NVFP4-QAD / NVFP4-QAD-MTP-GGUF (MTP + GGUF 変換)
- 代表: wallawalla47/...-NInferV3 (20,958 DL)

## 量子化仕様詳細

- weight: NVFP4 (block-scaled E2M1)
- 配布 format: safetensors (NVFP4) + GGUF 変換派生

## 注目度コメント

**強推し**。**focus = NVFP4**。W36/W47 の Qwen3.8 NVFP4 wave の延長で、本週は **QAD 系** が主流になった (素の NVFP4 PTQ から 1 段上の品質)。vLLM の NVFP4 Marlin backend で Hopper でも走る (TRT-LLM v1.3.0 の #Marlin 対応で serve 可能性が広がった)。
