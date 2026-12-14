---
id: "2026-W49-017"
type: "paper"
title: "Quantizing Diffusion LLMs under Parallel Decoding: Commitment Risk and the Parallelism Tax"
url: "https://arxiv.org/abs/2611.30587"
discovered: "2026-11-30"
published: "2026-11-23"
authors: [Huan Xu, Maosen Zhao, Pengtao Chen]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [diffusion-llm-quant, weight-only, activation-quant, low-bit-4]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

**diffusion LLM (dLLM) の W4A4 量子化**を、**実際の parallel decoder (閾値付き commit)** 下で初めて評価。cache 無しの固定 step sampler で calibrate した PTQ は、**forced commit 時に不可逆な誤り**を発生させる。

## 注目度コメント

dLLM は W36 の "Accelerating Diffusion Language Models" 系列 (Dream、LLaDA 系) の推論最適化と繋がる。量子化と decoder 設定の結合評価という方法論が重要。
