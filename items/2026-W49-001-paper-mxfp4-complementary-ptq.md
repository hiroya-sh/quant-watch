---
id: "2026-W49-001"
type: "paper"
title: "MXFP4 for LLM Inference: Complementary Post-Training Quantization Techniques and Their Interactions"
url: "https://arxiv.org/abs/2611.32873"
discovered: "2026-11-30"
published: "2026-11-24"
authors: [Natalia Frumkin, Alireza Khodamoradi, Kristof Denolf, Eric Dellinger]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [MXFP4, NVFP4, MXFP6, GPTQ, AWQ, SpinQuant]
tech: [weight-only, mixed-precision, rotation, microscaling-formats, low-bit-fp4, ptq]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

6 つの LLM × 3 microscaling format (MXFP6/MXFP4/NVFP4) で Hadamard rotation 粒度 × PTQ (GPTQ/AWQ/Spinquant) × scale 選択法を網羅的に走らせ、「**効くレシピは format ごとに違う**」ことを示した系統的ベンチマーク。両 format ともに 4bit 推論を達成するが、**片方で効く技が他方に転移しない**。

## 手法

- 6 モデル × 3 microscaling format の交差で、rotation 粒度、PTQ アルゴリズム、scale 選択を軸に PTQ レシピを変化
- MXFP4: Hadamard rotation から大きなゲイン、clip-aware scale search が決定的
- NVFP4: rotation の効果は小さく、scale selection は single search で十分

## 評価

- 対象モデル: Llama-3 / Qwen3 系ほか 6 LLM
- ビット幅: W4A4 (MXFP4/NVFP4/MXFP6)
- 精度劣化: format × レシピ組合せで報告
- スループット/メモリ: W47 SoScale と相補的な配布可能レシピを提示

## 既存手法との差分

W47 の SoScale (Hessian-based block scale selection) や H-Scale (per-group refine) と組み合わせ可能。「MXFP4 にはこれ、NVFP4 にはあれ」が初めて横並び比較で整理された。

## 注目度コメント

focus 手法 NVFP4 と、vLLM/TRT-LLM/ModelOpt が本週同時に NVFP4 を拡張している中で「レシピの format 依存」は実装選択に直結。火曜定例の分析枠の筆頭候補。
