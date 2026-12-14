---
id: "2026-W50-044"
type: paper
title: "Fine-Tuning Large Models on Smaller GPUs: Does Streaming the Model One Layer at a Time (Layer-Streamed QLoRA) Match Standard QLoRA?"
url: "https://arxiv.org/abs/2612.03585"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Ashwini Mandal, Kashish Bataju, Projan Shakya]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: [bitsandbytes]
tech: [low-bit-4, qat]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
QLoRA は frozen 重みを 4-bit 量子化し、低ランク LoRA のみ学習することで fine-tuning のメモリを削減。しかしそれでも大規模モデルは中小 GPU に乗らない。本論文は **"layer を 1 つずつ streaming"** する Layer-Streamed QLoRA を提案し、既存 QLoRA と精度/速度でどの程度 match するか実験評価。

## 手法
- **Layer streaming**:1 層ごとに GPU にロード → forward → unload。
- **LoRA adapter 保持**:LoRA は常駐。

## 評価
- 対象モデル: 大規模 LLM(abstract 内で詳細示唆、QLoRA 標準セット)
- Standard QLoRA との精度/速度比較

## 注目度コメント
小規模 GPU での fine-tuning 実務論文。GPTQModel の `CalibrationConfig(spill_path=...)`(layer 単位の校正 activation disk spill)と思想が近い。
