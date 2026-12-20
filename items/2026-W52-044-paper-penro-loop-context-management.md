---
id: "2026-W52-044"
type: paper
title: "Penro Loop: The Endless Ascent Inside a Finite Context Window"
url: "https://arxiv.org/abs/2612.27532"
discovered: "2026-12-21"
published: "2026-12-16"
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

標準 agent loop では task 進行とともに context が無制限に増え、prefix KV caching でも expanding history を繰り返し読む inference コストが増大。context window の拡大は capacity exhaustion を postpone するだけで、長 history を summary 圧縮すれば重要情報を失うリスク。本論文は **Penro Loop**: training-free の context 自己管理で、task 実行モデルが task semantics と inference cost 情報を組み合わせて動的に文脈を再構成する。

## 手法

- agent が自分の prefix KV / step cost を観測して "次に何を保持すべきか" を自身で決定。
- summary 圧縮は保留、semantic 単位の chunk 単位 retention。
- training-free、任意の agent frame work に適用。

## 評価

- 対象モデル: Qwen / Llama agent
- タスク: long-horizon tool-use (本文参照)
- 精度: baseline context truncation / summary より良い pass rate

## 注目度コメント

focus 外だが、agent + long-context で KV 管理が本質課題という点で W52 2612.21308 LatentJoin / 2612.22802 KV-Cheese / W52-023 PD Next と同系。
