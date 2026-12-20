---
id: "2026-W52-009"
type: hf-model
title: "DeepSeek-V4.1-Flash-1214 W52 community wave (88 variants, 15.2k DL)"
url: "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214"
discovered: "2026-12-21"
published: "2026-12-14"
base_model: "deepseek-ai/DeepSeek-V4.1-Flash-1214"
models: [deepseek-ai/DeepSeek-V4]
architectures: [transformer, moe]
methods: [GPTQ, AWQ, GGUF, EXL3, NVFP4, MXFP4]
tech: [weight-only, kv-cache-quant, moe-quant, low-bit-fp4, low-bit-fp8, low-bit-3, llamacpp-ready]
priority: high
sources: [hf-models]
status: new
related: []
---

## 日本語要約

DeepSeek-ai が **2026-12-12 深夜に DeepSeek-V4.1-Flash-1214** を公開 (base model DL 121,760)、本窓 12-14〜12-20 の間に **88 の量子化派生が投稿、合計 DL 15,175** のウェーブに。本家公式配布は FP8 (`transformers / safetensors / deepseek_v41` tag)、派生は **DSpark MRE (GPTQ)**、**cmf (GPTQ)**、**VQ-GGUF**、**MLX-Serve iQ-MLX-3bpw**、**MixedBit EXL3**、**INT8-W8A8-Dynamic / W4A8-W8A8-Hybrid**、**128GB-384E-IQ1M-GGUF (patrickbdevaney 447DL, 4GB 版)**、**NVIDIA NVFP4-Strata**、**EXL3 2.875bpw 2xSpark Abliterated**、**Native-MXFP4-TP3-3xSpark**、**TrellisMX-2.65bpw-FLARE**、**CPTC-2.35bpw-TP2-FLARE**、**AXERA-TECH AX8860-llama.cpp** など、**FLARE / CPTC / TrellisMX / IQ1M の新 trellis/mixed-bit フォーマット** が揃った点が W50/W51 の代表 wave との違い。

## 量子化仕様

- **ベースモデル**: deepseek-ai/DeepSeek-V4.1-Flash-1214 (2026-12-12T15:40 UTC、本週窓直前の release、DeepSeek V4 系の flash variant, 128K context, image-text-to-text)。
- **量子化手法 (代表例)**:
  - **MicaQuant/DeepSeek-V4.1-Flash-1214-DSpark-MRE** (DL 3,683, 最大): GPTQ ベースの **DSpark MRE (Multi-Rail Encoder)**
  - **infosave/DeepSeek-V4.1-Flash-1214-cmf** (DL 3,595): GPTQ cmf format
  - **Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF** (DL 1,367): Vector-Quantization GGUF
  - **ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-iQ-MLX-3.0bpw** (DL 633): MLX 3bpw iQ (Apple Silicon serve)
  - **thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3** (DL 492)
  - **patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF** (DL 447): 128GB HW で 384 experts を IQ1M に押し込んだ aggressive 量子化
  - **OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED** (DL 439, LK 37): uncensored merge + FP8
  - **ai-doubao/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic** (DL 477, LK 5): W8A8 動的量子化
  - **AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp** (DL 381): AXERA AX8860 edge NPU 向け llama.cpp
  - **local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.65bpw-FLARE** (DL 103, LK 9): **TrellisMX フォーマット + FLARE** (新)
  - **eidonix/DeepSeek-V4.1-Flash-1214-CPTC-2.35bpw-TP2-FLARE** (DL 41): **CPTC 2.35bpw + FLARE**
- **ビット幅**: 1-8 bit (IQ1M 1bit相当、2.35bpw/2.65bpw/2.875bpw/3bpw/4bit/W8A8 W4A8混在)
- **量子化対象**: weight + activation + KV (`INT8-W8A8-Dynamic` 等は activation 含む)
- **ファイルフォーマット**: GGUF / MLX / EXL3 / safetensors / AX8860 独自 / TrellisMX / CPTC / FLARE

## 精度報告

- 公式 release notes 未公開 (本家は model card 準備中)、派生側は benchmark 明示なし。
- 本家 DL 121k = **W50 の Qwen4-35B-A3B 3.7M に次ぐ**級。コミュニティ側の変種数 88 (W50 Qwen4 は 795) は少ないが、1 日あたり派生速度は W50 と同等。

## ダウンロード/利用状況

- 本家 DeepSeek-V4.1-Flash-1214: **DL 121,760**、コミュニティ量子化 wave total DL **15,175**。
- DeepSeek-V4.1 系の engine 側: TRT-LLM v1.4.0rc7 (本週 W52-001) が 4×SM120 (RTX PRO 6000) Modeling V2 ターゲット追加、llama.cpp b13467 (本週 W52-004) が M5 Ultra 256GB で full 動作確認。
- **新フォーマット集結**: FLARE (local-inference-lab)、TrellisMX (2.65/2.875bpw)、CPTC (2.35bpw)、IQ1M (128GB-384E) は W45-W50 時点で単発だったが、本週 DeepSeek-V4.1-Flash-1214 wave で 1 base model 上に集約され **community の新フォーマット登竜門** 化。

## 注目度コメント

**最強推し級の HF wave**。focus method `NVFP4` + `MXFP4`、focus tech `moe-quant` + `kv-cache-quant` + `low-bit-fp4` が 1 ベースモデル上で揃い、engine 側 (TRT-LLM rc7 + llama.cpp v1.2.0) と同週同期。Hiroya が **vLLM で評価実験を回せる DeepSeek-V4.1-Flash-1214 NVFP4/FP8 推奨配布** を特定する時の起点。
