---
id: "2026-W49-035"
type: "paper"
title: "JointQ: Joint Scale-and-Integer Quantization for Large Language Models"
url: "https://arxiv.org/abs/2611.20384"
discovered: "2026-11-30"
published: "2026-11-16"
authors: [Keiji Kimura, Yuma Ichikawa]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [GPTQ, JointQ]
tech: [weight-only, ptq, per-channel, block-wise]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

GPTQ は greedy に「連続 scale」と「離散整数」を**別々**に最適化するが、group-wise では scale が Hessian で coupling する。JointQ は **closed-form 最適 scale を各整数候補ごとに同時評価**して GPTQ 解を refine。

## 注目度コメント

GPTQModel v7.11-v7.12 で NVFP4 / MoE 計算の修正が入った直後に、**GPTQ 本体を代替する refinement 系列**が出た。実装 porting 候補。
