---
id: "2026-W52-012"
type: hf-model
title: "google/gemma-4 W52 community wave (12 variants) — 15 週連続 engine ゼロの streak break 同期"
url: "https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4"
discovered: "2026-12-21"
published: "2026-12-14"
base_model: "google/gemma-4"
models: [google/gemma-4]
architectures: [transformer, moe]
methods: [NVFP4, GPTQ]
tech: [weight-only, low-bit-fp4, mixed-precision, llamacpp-ready]
priority: high
sources: [hf-models]
status: new
related: []
---

## 日本語要約

focus model `google/gemma-4` の community 量子化 wave が **12 変種** 本週着地、engine 側 llama.cpp (W52-004) が **W36 以降 15 週連続の "gemma-4 engine ゼロ" streak を同週に break** したことと同期。gemma-4-12B-it / 26B-A4B-it / 31B-it の 3 サイズと E4B-it SFT variant が揃い、NVFP4 (hletrd 系 3 本 DL 118)、GPTQ-INT4 (drakarah 系 2 本 DL 48, 22)、w3a16-g64-ct (AlanHuang99)、INT8 (lokeshe09)、heretic/uncensored GGUF (ggufvault) が出揃った。llm-compressor 0.16.0 (W52-006) の **AWQ Gemma4 dynamic mappings (#3347)** も同週で、**gemma-4 量子化が engine/calibration/community の 3 層で初めて同時進行した週**。

## 量子化仕様

- **ベースモデル**:
  - google/gemma-4-12B-it (dense 12B)
  - google/gemma-4-26B-A4B-it (MoE 26B 総 - 4B activated)
  - google/gemma-4-31B-it (dense 31B)
  - google/gemma-4-E4B-it (eagle series)
- **量子化手法 (代表例)**:
  - **hletrd/gemma-4-12B-it-Uncensored-NVFP4** (DL 49): NVFP4 uncensored
  - **hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4** (DL 35): NVFP4 MoE uncensored (llama.cpp b13522 benchmark 対象の 26B-A4B 系)
  - **hletrd/gemma-4-31B-it-Uncensored-NVFP4** (DL 34): NVFP4 31B uncensored (llama.cpp b13393 benchmark 対象)
  - **rariruluis/gemma-4-26B-A4B-it-NVFP4-FP8** (DL 28): NVFP4 weight + FP8 activation
  - **drakarah/gemma-4-12B-it-GPTQ-INT4** (DL 26): GPTQ W4A16
  - **drakarah/gemma-4-26B-A4B-it-INT4** (DL 22): GPTQ MoE W4A16
  - **AlanHuang99/gemma-4-31B-it-w3a16-g64-ct** (DL 21): compressed-tensors W3A16 g64 (低ビット)
  - **lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-INT8** (DL 4)
  - **ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF / GGUF**: i1-GGUF (imatrix calibrated)
  - **exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp / oQ6e-mtp**: oQ4e/oQ6e (OneQuant-exact 4bit/6bit) + MTP support
- **ビット幅**: 3bit (w3a16) 〜 8bit (INT8 lokeshe09)、NVFP4 (4bit FP) が最頻
- **量子化対象**: weight only (NVFP4/GPTQ/w3a16)、一部 weight+activation (NVFP4-FP8 rariruluis)
- **ファイルフォーマット**: safetensors (NVFP4), GGUF (ggufvault heretic / i1-GGUF), compressed-tensors (AlanHuang99 w3a16, drakarah INT4), oQ4e/oQ6e (exa-quants 独自 trellis)

## 精度報告

- 派生側 benchmark 公開なし。
- **engine 側 benchmark (llama.cpp b13393, RTX 5090)**: `gemma-4-26B-A4B +7.3%, gemma-4-31B +2.6% decode` (NVFP4 decode optimization 後)。

## ダウンロード/利用状況

- 12 派生 / 219 DL は小規模だが、**gemma-4 wave としては W50 以降で最大**。W50-W51 は NVFP4 engine 側ゼロ → community もゼロの連動だったが、本週は engine 側 gemma-4 動き (llama.cpp 4 build + llm-compressor AWQ dynamic mapping) と community wave が **同週で初めて揃った**。
- 新 trusted org `exa-quants` が **oQ4e/oQ6e (OneQuant-exact) + MTP support** で高品位派生を提供、ggufvault が i1-GGUF (imatrix calibrated) で llama.cpp 側の imatrix default 化 (本週 llm-compressor 0.16.0 も imatrix default) と足並み。

## 注目度コメント

**最強推し (focus 直撃)**。focus model `google/gemma-4` が **W36 以降 15 週連続ゼロ → W52 で engine/calibration/community 3 層同時動き** に転換、Hiroya focus 判定の最大イベント。本週の engine 側 "gemma-4" 言及 (llama.cpp b13393 NVFP4 benchmark, b13407 Adreno MTP drafter, b13534 Vulkan DK=256/512 fallback, llm-compressor 0.16.0 AWQ Gemma4 dynamic mapping) と、community の NVFP4/GPTQ/imatrix 全フォーマット 12 派生が同週に揃うのは注目に値する。Hiroya の火曜定例の focus 継続判断の起点。
