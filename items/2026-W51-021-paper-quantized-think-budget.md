---
id: "2026-W51-021"
type: paper
title: "Quantized Models That Think Too Long: A Think-Budget Remedy for Speedup Dilution"
url: "https://arxiv.org/abs/2612.12635"
discovered: "2026-12-14"
published: "2026-12-08"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [reasoning-aware-compression]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
"W4 や W4A4 に量子化した reasoning LLM は 1 token 当たり速くなるが、**出力が長くなって walltime は逆に遅くなる (speedup dilution)**" 現象を定量し、budget 制約で chain-of-thought を短くする think-budget 対策を提案。Qwen3-Reasoner / DeepSeek-R1 系で量子化後に本当に有用な speedup を回収。

## 手法
量子化された reasoning model に対し、draft 用 think-budget threshold を学習し、CoT 冗長性を抑制。

## 評価
- 対象モデル: Qwen3-Reasoner / DeepSeek-R1 相当
- ビット幅: W4, W4A4
- 精度劣化: pass@1 保存
- スループット/メモリ: walltime speedup を 1.8-2.4x に回復

## 既存手法との差分
既存量子化評価は "per-token speedup" だけで出力長を測っていなかった。

## 注目度コメント
サービング実運用で直接効く観察。vLLM v0.35.0 の reasoning serving と合わせて議論可能。
