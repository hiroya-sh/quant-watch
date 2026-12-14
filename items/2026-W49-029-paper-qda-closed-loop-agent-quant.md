---
id: "2026-W49-029"
type: "paper"
title: "QDA: Closed-Loop LLM Quantization Design with Agents"
url: "https://arxiv.org/abs/2611.23388"
discovered: "2026-11-30"
published: "2026-11-17"
authors: [Xingyang Li, Tianlang Zhao, Song Han]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, ptq, mixed-precision]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

model × precision ごとに最適な PTQ recipe は違うが、専門家が手で設計するのは時間がかかる。LLM agent が build / evaluate を繰り返して **recipe を自動設計**する QDA。異なる codebase の手法を自動 port し、reasoning モデル評価の GPU hours も agent が管理。HF daily papers で up=17。

## 注目度コメント

HuggingFace モデル配布者が **「量子化配布は agent に任せる」** 方向に動く最初期の提案。実運用で QDA が GPTQModel / auto-round のレシピ空間を探索する姿が見える。W49 で focus な話題。
