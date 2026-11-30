---
id: "2026-W49-048"
type: "hf-model"
title: "Inkling-2-Mini 量子化ウェーブ (GGUF/GPTQ/MLX/MXFP4 多format)"
url: "https://huggingface.co/mradermacher/Inkling-2-Mini-Uncensored-i1-GGUF"
discovered: "2026-11-30"
published: "2026-11-18"
base_model: "Inkling-2-Mini"
models: []
architectures: [transformer]
methods: [GGUF, GPTQ, MXFP4]
tech: [weight-only, low-bit-2, low-bit-3, low-bit-4, llamacpp-ready]
priority: "normal"
sources: [hf-models]
status: "new"
related: []
---

## 日本語要約

**Inkling-2-Mini** が本週に登場し、**GGUF (>50 variants)、GPTQ (W4A16-g128)、MLX 2/3/4bit、MXFP4** の多 format 配布が同時並行で発生。Uncensored / Heretic / ROGUE / Nib-Pack など派生が多く、DL 合計は wave として **60,000 超**。特に bouroo/Inkling-2-Mini-MXFP4 (1,324 DL) で MXFP4 配布も確認。

## 量子化仕様

- ベースモデル: Inkling-2-Mini (新規モデル、taxonomy 未登録)
- 代表 variant: mradermacher/*-i1-GGUF (imatrix, 23,555 DL トップ)、barozp/*-MTPLX-3bit (MLX 3bit)、VisualInference/*-MLX-2bit (低 bit MLX)、Wa1k3r/*-8Q-RCO-GPTQ
- 量子化 format: GGUF (imatrix / 標準), GPTQ W4A16-g128, MLX 2/3/4bit, MXFP4

## 注目度コメント

新規モデル wave として taxonomy models 追加候補 (`Inkling-2-Mini`)。MXFP4 配布の存在は Rubin 時代の受け皿として注視。
