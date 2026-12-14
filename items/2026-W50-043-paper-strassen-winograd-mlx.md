---
id: "2026-W50-043"
type: paper
title: "Strassen-Winograd Matrix Multiplies and Apple Silicon: Two Fast Things That Go Fast Together"
url: "https://arxiv.org/abs/2612.03052"
discovered: "2026-12-07"
published: "2026-12-02"
authors: [David G. Andersen]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: []
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Apple Silicon 上の local LLM serving の prefill 実行時間の **84-94% が matmul**。M1-M4 の unified memory は compute/memory 帯域比が比較的均衡 → **余分な memory traffic と引き換えに総計算を減らす Strassen-Winograd 系の sub-cubic matmul** が本当に効く条件が揃っている。DropKS は system GEMM に薄く巻いた wrapper で、prefill を高速化。

## 手法
- **DropKS wrapper**:system GEMM(Accelerate / MLX)を落とさず Strassen-Winograd を呼ぶ。
- **Memory traffic vs compute trade-off**:Apple Silicon 専用に調整。

## 評価
- 対象: local LLM prefill on M1-M4。
- スループット: prefill 高速化。

## 注目度コメント
Apple Silicon エコシステム向けの実装論文。[[items/2026-W50-004-github-llamacpp-b12857-b13030|llama.cpp b13030 Metal F8_E4M3]] の prefill 改善と組み合わせると Mac LLM serving の底上げに繋がる。
