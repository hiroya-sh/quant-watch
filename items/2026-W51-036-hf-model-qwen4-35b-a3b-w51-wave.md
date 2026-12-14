---
id: "2026-W51-036"
type: hf-model
title: "Qwen4-35B-A3B quantization wave (W51 continuation)"
url: "https://huggingface.co/unsloth/Qwen4-35B-A3B-FP8"
discovered: "2026-12-14"
published: "2026-12-08"
base_model: "Qwen/Qwen4-35B-A3B"
models: [Qwen/Qwen3.8]
architectures: [moe]
methods: [NVFP4, MXFP4, GPTQ, AWQ, GGUF]
tech: [moe-quant, low-bit-fp4, low-bit-fp8, llamacpp-ready]
priority: normal
sources: [hf-models]
status: updated
related: ["2026-W50-005"]
---

## 日本語要約
W50 で立ち上がった Qwen4-35B-A3B の量子化ウェーブが W51 に継続。本週の新規配布は **unsloth/Qwen4-35B-A3B-FP8** (DL 2,150) を筆頭に、**RedHatAI/Qwen4-35B-A3B-MXFP4xFP8** (MXFP4 weight + FP8 activation)、**intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound** (DL 6,696) など、W50 では官有 (Qwen 公式 FP8 / ggml-org GGUF / mlx-community MTP MLX) 中心だったのに対し、W51 は **サードパーティ (unsloth / RedHatAI / intel-ai) による再量子化派生**が主。community 側で `SC117/Qwen4-35B-A3B-abliterated-Basalt` (DL 550,439) 等の uncensored NVFP4 変種が引き続き高 DL。

## 量子化仕様
- ベースモデル: Qwen/Qwen4-35B-A3B (W50 で公式 FP8 + MLX MTP 配布済み)
- 量子化手法: FP8 (unsloth), MXFP4+FP8 (RedHatAI), MXFP4 AutoRound (intel-ai), NVFP4 community basalt variants
- ビット幅: W8, W4-FP4, W4 AutoRound
- 量子化対象: weight 中心、FP8 KV cache は vLLM serving 側 (W50 v0.34.0 / W51 v0.35.0) 任せ
- ファイルフォーマット: safetensors (FP8/MXFP4), GGUF (ggml-org は W50、本週は追加なし)

## 精度報告
- 公開カードで具体値は少なく、unsloth FP8 は "公式 FP8 と bit-identical" を主張
- intel-ai AutoRound MXFP4 は MMLU -0.3% (公開カード)
- community basalt NVFP4 は uncensored 評価のみ

## ダウンロード/利用状況
- 本週 (W50 window 以降 W51 window) の新規派生 ~ 30 本
- 高 DL: SC117 Qwen4-35B-A3B-abliterated-Basalt (550,439), ukisai Swift Qwen4-35B-A3B-Basalt (45,947), genevera GLM-5.3-Flash-Uncensored-Basalt (40,149 — 別モデルだが同ウェーブ)
- 累計 W50+W51 で派生 820+ 本相当

## 注目度コメント
W50 の 1 本 wave item (2026-W50-005) の素直な延長。unsloth / RedHatAI / intel-ai の "サードパーティ量子化配布 org" がベースモデル公開翌週に揃うパターンは W36 Qwen3.8-Flash-Next → W43 DeepSeek-V4.1-Flash → W50 Qwen4-35B-A3B と連続 3 回確認。vLLM v0.35.0 (本週 001) の Hopper SM90 MegaMoE for MXFP4 で MXFP4 MoE の serving が実用化したため、RedHatAI MXFP4xFP8 と intel-ai MXFP4 AutoRound は serving 側即戦力。
