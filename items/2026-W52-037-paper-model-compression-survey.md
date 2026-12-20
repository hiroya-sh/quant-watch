---
id: "2026-W52-037"
type: paper
title: "Model Compression and Inference Acceleration for Large Language Models: A Survey"
url: "https://arxiv.org/abs/2612.27335"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [ptq, qat, kv-cache-quant, mixed-precision]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

LLM が scale、multimodal context、reasoning chain で長大化する中、shared weight が static cost を、sequential decoding と増大する KV cache が per-request cost を支配。本 survey は **model compression (offline)** と **inference acceleration (runtime)** という従来は別物として扱われていた 2 paradigm を統一視点で整理、どちらを選ぶべきか / 精度/速度を保つための実運用決定 / 両者を組み合わせるべき場面を明確化。

## 手法

- 従来の分類:  model compression = PTQ / QAT / pruning / distillation; inference acceleration = paged attention / speculative decoding / sparse attention / KV offload。
- 本 survey の軸: static cost vs per-request cost、offline / runtime、accuracy-recoverability。
- 選択ガイド: hardware target × model shape × workload pattern の決定木を提示。

## 評価

- Review 論文 (実験なし)

## 注目度コメント

W52 で KV 量子化 / rotation / sink rounding / shadow key / safety audit / cross-architecture MX 等が同時着地する中、整理論文として有用。Hiroya の火曜定例の資料下地に。
