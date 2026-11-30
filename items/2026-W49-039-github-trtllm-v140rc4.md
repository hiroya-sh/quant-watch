---
id: "2026-W49-039"
type: "github"
subtype: "library"
title: "NVIDIA/TensorRT-LLM: v1.4.0rc4"
url: "https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc4"
discovered: "2026-11-30"
published: "2026-11-18"
repo: "NVIDIA/TensorRT-LLM"
release_tag: "v1.4.0rc4"
models: [moonshotai/Kimi-K2.7, zai-org/GLM-5.2, Qwen/Qwen3, MiniMaxAI/MiniMax-M3]
architectures: [transformer, moe]
methods: [NVFP4, FP8, MXFP8]
tech: [kv-cache-quant, moe-quant, low-bit-fp4, trtllm-ready]
priority: "normal"
sources: [github]
status: "new"
related: []
---

## 日本語要約

v1.4 系の rc4。**compressed-tensors NVFP4 MoE packaging for MiniMax-M3** (#20847)、GLM-5.2 NVFP4 high-throughput / low-latency Modeling V2 target (#21585/#21380/#21590)、Qwen3 dense FP8 + Qwen3 MoE BF16 qualification for ModelExpress (#20766/#20767/#20765)。Known: Kimi K3 DSpark + MegaMoE CuTe DSL TEP + CUDA graphs が GB300 warmup で hang、Kimi K3 NVFP4 KV が B300 で init 失敗 (FP4 MLA quant 適用対象外)。

## 量子化関連の変更点

- compressed-tensors NVFP4 MoE packaging (MiniMax-M3)
- GLM-5.2 NVFP4 Modeling V2 target
- Qwen3 FP8/BF16 for ModelExpress

## 影響範囲

- known issue 多数。stable は v1.3.0 を使うべき
