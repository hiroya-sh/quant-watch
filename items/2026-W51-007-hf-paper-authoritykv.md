---
id: "2026-W51-007"
type: hf-paper
title: "AuthorityKV: Preventing Authority Reversals in KV-Cache Compression"
url: "https://huggingface.co/papers/2612.14376"
arxiv_url: "https://arxiv.org/abs/2612.14376"
discovered: "2026-12-14"
published: "2026-12-10"
authors: []
hf_upvotes: 4
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-eviction, kv-cache-compression-non-quant]
priority: high
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約
KV cache 圧縮(量子化 / eviction / merge いずれも)が引き起こす**権威反転 (authority reversal)** — 正しい事実根拠を持つトークンの attention weight が、圧縮後に誤情報を持つトークンより下がる現象 — を**定量化し、閾値ベースで予防する**手法 AuthorityKV。従来の "accuracy 低下" だけでは見えなかった **factual correctness の非単調な崩壊**(2.5 bit で突然多数派逆転)を可視化し、layer × head ごとの "authority 保存率" を見ながら圧縮度を動的調整。KV quant の "quality cliff" (W36 SemKV) の因果分解版。

## 手法
(1) attention score ベースの **authority metric** = 正解根拠トークンへの attention 比率、(2) layer × head 単位で authority 保存率 >= τ を満たすように圧縮度を上限から段階的に下げる、(3) 既存の KV quant (NVFP4 / INT4 KV / trellis) に orthogonal に適用可能。

## 評価
- 対象モデル: 中規模 LLM (Llama-3-8B 系中心)、open-book QA ベンチ
- ビット幅: 既存 KV quant 手法(INT4 KV, NVFP4 KV)+ AuthorityKV 制御
- 精度劣化: 固定ビット時にベースラインより factual accuracy を顕著に保存 / 同 accuracy ならより aggressive な圧縮
- スループット/メモリ: 動的ビット幅のため memory saving は worst case bound

## HF Papersでの注目度
- upvote数: 4
- コメントの傾向: 既存 attention-sink / H2O eviction との関係を問うもの中心

## 注目度コメント
KV cache quant の focus 直撃。W36 の SemKV (quality cliff) と W50 の Faithfulness Is Not Free (RAG + INT4 KV 悪化) の系譜で、**"どこで KV 圧縮が破綻するか" の診断を論文側に取り戻す**流れ。火曜で SealKV (W50 強推し) / BiTonic (本週 010) と並べて "KV 2-4 bit の実用化と評価枠" のパネル化。
