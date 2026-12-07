---
id: "2026-W50-035"
type: paper
title: "Prefix-LM: Prefix-Invariant Transformers for Width-Adaptive Progressive Inference"
url: "https://arxiv.org/abs/2611.41819"
discovered: "2026-12-07"
published: "2026-11-30"
authors: [Riccardo Zaccone, Avi Trost, Martín Bravo]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [mixed-precision, latent-compaction]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
LLM の自動回帰生成は token ごとの難易度に差があるのに、monolithic モデルは常に同じ計算を使う。progressive inference は "必要に応じて表現を詰める" が、早期出口 (early exit) は深さ軸で動くのに対し、本論文は **幅軸(hidden dim)** で width-adaptive な progressive inference を提案。**Prefix-invariant Transformer** は prefix の順序に依存しない構造で、幅の切り替えを安全に実現。

## 手法
- **Prefix-invariant architecture**:prefix の表現が幅切替で保存される設計。
- **Width-adaptive scheduler**:token 難易度に応じて幅を選ぶ。

## 評価
- 精度/速度 trade-off を depth-only early exit と比較

## 注目度コメント
progressive inference 系で width 軸は少数派。量子化とは直交だが、quantized 推論の "必要分だけ計算" の方針と親和。
