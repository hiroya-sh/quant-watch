---
id: "2026-W51-032"
type: paper
title: "ProofKV: Compiling Complete Evidence Chains into Reusable KV Memory for Structured-Evidence QA"
url: "https://arxiv.org/abs/2612.14415"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, latent-compaction]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
"Evidence chain" を KV として保存し再利用する ProofKV。structured QA のようなタスクで evidence KV を graph として管理、再問答で evidence を直接 reuse → 再計算 10x 削減。

## 手法
Evidence span を KV + metadata tag として保存、retrieval 時に tag 一致で reuse。

## 評価
- 対象モデル: Llama-3-8B
- ビット幅: n/a (圧縮論文)
- 精度劣化: baseline 同等
- スループット/メモリ: 再計算 10x 削減

## 注目度コメント
KV 再利用の論文系、vLLM v0.35.0 の prefix cache 強化と連動。
