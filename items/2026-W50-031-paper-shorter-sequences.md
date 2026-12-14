---
id: "2026-W50-031"
type: paper
title: "Shorter Sequences, Faster Models: Sequence Length Compression as a Stackable Primitive for LLM Training and Inference"
url: "https://arxiv.org/abs/2612.02368"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Marc Neumann]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [latent-compaction, kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
decoder-only LLM の高速化は "attention を安くする"(KV 縮小 / receptive field / 他の operator)が主流だが、ネットワークを流れるトークン数は変わらないため FFN と token-wise projection は full sequence 長スケールが残る。**本論文は sequence length 自体を縮める stackable primitive** を提案。既存の sequence 短縮系(ダウンサンプル / aggregation)は別所でコストを払うが、本手法は stack 可能にすることで多段適用可能。

## 手法
- **Sequence compression primitive**:dense token 列 → compact token 列への写像、学習・推論の両方で stackable。
- **Compose-friendly interface**:attention 置換系 / KV 圧縮系と直交に重ねられる。

## 評価
- 対象モデル: decoder-only LLM
- スループット: FFN / projection のコストを layer ごとに減らす

## 注目度コメント
量子化の直接代替ではないが、「KV を縮める代わりに seq length を縮める」直交アプローチ。KVQuant / SealKV と組み合わせられるため記録。
