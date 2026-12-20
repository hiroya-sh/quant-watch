---
id: "2026-W52-043"
type: paper
title: "Knowing the Questions before the Exam: Enabling Selective Memory in Linear Attention Layers"
url: "https://arxiv.org/abs/2612.25687"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [linear-attention, hybrid, rwkv]
methods: []
tech: [latent-compaction, kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

linear-attention LM は入力を固定サイズ state に compact、token 処理中にどの情報を残すか判断。この種の compressed attention model は long-form generation (agentic workload) に適する。agentic タスクでは question/hint が事前に与えられることが多く、state 選択を容易にすべき。本論文は multi-doc QA で "question を context の前 vs 後" に置いて検証、recurrent model (RWKV-7 7.2B) と hybrid の両方で、期待に反し **hint 前置での利得が限定的** と示す。

## 手法

- question を context の前 / 後に配置した QA を構築。
- state compact モデルがどのように情報を取捨するか、hint 前置と後置で比較。
- hint 前置での利得が小さい事実から、state selection が hint-blind に近い動作をしている診断。

## 評価

- 対象モデル: RWKV-7 7.2B, Jamba 系 hybrid
- 精度: hint 前置 vs 後置の gap を定量化

## 注目度コメント

focus `architectures` の mamba/gla 系 (deprioritize 外) の運用診断。hybrid LLM の state compact 挙動を実機診断、W52 2612.27979 ReBasis / 2612.28848 Kwen と対で hybrid state 管理 3 本連続。
