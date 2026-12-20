---
id: "2026-W52-029"
type: paper
title: "KV-Cheese: Proactive Learned KV Eviction for Long-Horizon Agents"
url: "https://arxiv.org/abs/2612.22802"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-eviction, kv-cache-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

long-horizon tool-using agent では exploratory reasoning と tool observation が常駐 context の 2/3 を占め GPU メモリを枯渇、prefix cache thrashing を引き起こす。architectural compression や量子化で per-token KV footprint は減るが、attention cache は trajectory 長で増加、training-free eviction heuristic は pass rate は変わらずとも model turn / tool call を増やす。KV-CHEESE は **proactive learned KV eviction + low-intrusion sparse serving runtime** を co-design、軽量な runtime を乗せる。

## 手法

- 各 tool output ごとに学習済み classifier が将来の attention mass を予測、不要エントリを proactive に evict。
- sparse serving runtime は runtime-level intervention を最小化、prefix cache 整合を保ったまま eviction を適用。

## 評価

- 対象モデル: Llama / Qwen 系 long-horizon agent (SWE-bench / AgentBench)
- 精度劣化: baseline training-free eviction 比で pass rate 保持 + model turn / tool call 削減

## 注目度コメント

focus tech `kv-cache-eviction` は focus 直接外だが、`kv-cache-quant` と並ぶ KV 管理軸。W52 2612.20810 や W51 Agent 系 overflow と合わせて、Agent + KV 管理の論文が引き続き本週も多い。
