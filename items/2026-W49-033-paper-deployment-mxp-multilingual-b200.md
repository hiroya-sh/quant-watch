---
id: "2026-W49-033"
type: "paper"
title: "Beyond Bitwidth: Deployment-Constrained Mixed-Precision Quantization for Multilingual LLM Inference on NVIDIA Blackwell"
url: "https://arxiv.org/abs/2611.21974"
discovered: "2026-11-30"
published: "2026-11-16"
authors: [Hyojung Han]
venue: "arXiv"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: [GPTQ, NVFP4]
tech: [weight-only, mixed-precision, low-bit-2, low-bit-3, low-bit-fp4]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

Qwen3-8B を **B200 + vLLM** で INT2/INT3/GPTQ/NVFP4 + mixed-precision で評価。全 144 fused linear の native packed 実行を検証し、韓国語 / 英語 / 数値 / 推論の品質ゲートで測定。**INT2 7 grid 全て崩壊、module restoration は非線形で、韓国語と推論の感度順位が分離**。

## 注目度コメント

B200 + vLLM の **実測ベース**の多言語評価。vllm_runnable_ground_truth (fp8-kv, NVFP4, MXFP4, AWQ, GPTQ, compressed-tensors) の運用根拠に使える。
