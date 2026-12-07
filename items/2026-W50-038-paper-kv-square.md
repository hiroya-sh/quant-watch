---
id: "2026-W50-038"
type: paper
title: "KV²: A Self-Refining KV Cache"
url: "https://arxiv.org/abs/2610.03198"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Johannes Wesch, Danni Liu, Jan Niehues]
venue: "arXiv (cs.LG, v2 updated)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: updated
related: []
---

## 日本語要約
KV cache の memory footprint が長文脈モデル実運用の制約。**事前に 1 回だけ prefill した context が後で多くのクエリに使われる "reusable" 設定**では、query-agnostic な圧縮が cost/quality trade-off を生む:軽量 estimator は安いが不正確、full-context reconstruction scoring は正確だが prompt 全体を再処理。KV² は selective な 自己精緻化で、両者の中間を突く query-agnostic KV 圧縮。v2 update。

## 手法
- **Selective self-refinement**:精緻化が必要な span のみ再評価。
- query-agnostic。

## 評価
- 再利用シナリオでの quality-vs-cost。

## 注目度コメント
v2 update。RAG + agentic serving の受け皿として [[items/2026-W50-033-paper-carve-rag|CARVE]] と並走。
