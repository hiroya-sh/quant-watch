---
id: "2026-W51-014"
type: paper
title: "GALA: Global Amortized Latent Attention for KV Cache Compression"
url: "https://arxiv.org/abs/2612.10105"
discovered: "2026-12-14"
published: "2026-12-06"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, latent-compaction, kv-cache-compression-non-quant, long-context-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
MLA 系 (DeepSeek-V3 系) の latent KV を **グローバルに amortize して保存量をさらに削減**する GALA。従来 MLA は "layer ごとに per-head の latent KV を圧縮" だったのを、layer 間で **shared global latent code を導入し、layer 固有は residual のみ** で表現。DeepSeek-V4-671B 相当モデルで KV memory を元 MLA 比 1.6-2.1x さらに削減し精度劣化なし。

## 手法
Prefill 時に layer 0 で global latent code を作り、layer 1..L は residual のみ保存。decode では global code は共有、residual は per-layer。NVFP4 や INT4 の weight-only 量子化と組み合わせても分解系として直交。

## 評価
- 対象モデル: DeepSeek-V4-671B / DeepSeek-V4.1-Flash
- ビット幅: 本論文は圧縮率のみを論じ、量子化は orthogonal
- 精度劣化: HumanEval / MMLU / RULER で元 MLA 同等
- スループット/メモリ: KV memory 1.6-2.1x 追加削減

## 既存手法との差分
既存 MLA / latent attention は layer 内で閉じていたが、GALA は "layer 間の相関を global code にまとめる" 位相変換を導入。前週 W50 でも latent 系の記事が多かったが、本論文は "layer-across" で統合。

## 注目度コメント
DeepSeek-V4 系の long-context サーブで vLLM v0.35.0 の KV 容量と直結。focus kv-cache-quant + DeepSeek-V4 と対で紹介できる。
