---
id: "2026-W50-032"
type: paper
title: "AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection"
url: "https://arxiv.org/abs/2612.01782"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Shanchen Pang, Junyi Li, Chenhao Zhang]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, kv-cache-eviction]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
既存 KV 圧縮は accumulated attention score や固定位置ルールで token 重要度を推定し低価値トークンを eviction するが、トークン単位の保持判断では **critical evidence の連続性が切れ、低冗長スパンが不完全化**する。AlignKV は **"future-use distillation"**(将来の attention 使用を教師に蒸留)+ **block-aligned KV selection**(block 内で連続保持を強制)で、evidence 全体を exact に recover する。

## 手法
- **Future-use distillation**:将来の attention score を予測する軽量モデルを学習。
- **Block-aligned selection**:eviction を block 単位にそろえ、evidence span の連続性を保証。

## 評価
- 対象モデル: long-context LLM
- ビット幅: KV 保持率(eviction rate)
- 精度劣化: 既存 eviction 比で evidence recovery が改善

## 注目度コメント
[[items/2026-W50-036-paper-ravel-kv|RAVEL-KV]] が eviction の request-level failure を可視化したのと対で、本論文は "どう直すか" を提案。火曜定例の KV ブロック候補。
