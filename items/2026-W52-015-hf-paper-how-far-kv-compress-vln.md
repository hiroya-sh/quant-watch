---
id: "2026-W52-015"
type: hf-paper
title: "How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation"
url: "https://huggingface.co/papers/2612.06975"
arxiv_url: "https://arxiv.org/abs/2612.06975"
discovered: "2026-12-21"
published: "2026-12-04"
authors: []
hf_upvotes: 7
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-eviction, mixed-precision]
priority: normal
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約

Vision-and-Language Navigation (VLN) agent の visual KV cache 圧縮は、「どの entry を残すか」「どの精度で保存するか」の 2 決定に分かれる。既存の hybrid 手法はこの両者を単一の attention-based importance ranking から導くが、本論文は **削除コストが高い entry でも低精度保存は許容** できるケースがあると指摘。local 解析によれば、attention は entry の "使用度" を測るが、削除と量子化は entry への作用が異なる。NaVILA / NaVid / StreamVLN の controlled offline 実験で、測定 ranking を operation (削除 vs 量子化) にマッチさせると reference-action NLL が 2-11% 改善。

## 手法

- 削除 operation 用 ranking と量子化 operation 用 ranking を分離。
- 削除は attention mass、量子化は per-entry quantization sensitivity (活性度分散) で scoring。
- 両 ranking を演算ごとに適用、operating point を保つ。

## 評価

- 対象モデル: NaVILA, NaVid, StreamVLN (VLN agents)
- ビット幅: 4-8 bit KV
- 精度劣化: 既存 (ranking 共用) 比で reference-action NLL **-2% から -11%**

## HF Papersでの注目度

- **upvote 数: 7** (本週 HF daily の KV 圧縮関連で中位)
- コメントの傾向: VLN agent 特化だが、"削除と量子化は違う最適化対象" という原則が一般化可能。

## 注目度コメント

focus tech `kv-cache-quant` 直撃。W50-W52 で "KV 圧縮の壊れ方診断" (W50 Faithfulness Is Not Free / W51 AuthorityKV / W52 FaithKV, W52 AOD) の系列に対し、本論文は **"壊し方を2 operation に分けて最適化"** 側の論法。VLN 以外の long-context LLM にも適用可能な design principle。
