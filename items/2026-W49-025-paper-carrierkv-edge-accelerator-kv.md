---
id: "2026-W49-025"
type: "paper"
title: "CarrierKV: An Edge LLM Accelerator with Positional Carrier Decomposition for Low-Bit KV Cache"
url: "https://arxiv.org/abs/2611.26857"
discovered: "2026-11-30"
published: "2026-11-19"
authors: [Junyi Luo, Xinting Jiang, Ruichen Qi]
venue: "arXiv"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: [NVFP4, CarrierKV]
tech: [kv-cache-quant, low-bit-fp4, rotation, pre-rope-quant]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

Qwen3-4B で **NVFP4 KV が 32K RULER を 92.6 → 79.4、Hadamard rotation 併用で 57.7 に悪化**することを定量化。key energy の大部分は **RoPE が回す positional carrier 1 vector / head** で、これが block scale を独占し content の SQNR を 1bit 分食っている。これを切り離す Edge 向けアクセラレータ。

## 注目度コメント

**focus = kv-cache-quant** の深掘り。NVFP4 KV の「なぜ落ちるか」を positional carrier という具体対象に帰着させた希少論文。vLLM NVFP4 KV の品質改善に直結する示唆。
