---
id: "2026-W50-034"
type: paper
title: "Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt"
url: "https://arxiv.org/abs/2612.00909"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Hriday Ampavatina, Magdalini Eirinaki]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-eviction]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
LLM エージェントの長セッションは **同じ system prompt(エージェント指示 + ツールドキュメント)で始まる**。serving engine は共有 prefix を 1 度だけ保存するため、session 単位で eviction してもメモリ解放に繋がらず、一方で session はツール呼び出しに必要な情報を失う。本論文は既存 KV eviction policy がこの現実を無視して "全トークン均一扱い" する問題を測定する初の請作。

## 手法
- **Shared prefix-aware evaluation**:eviction policy の効果を shared prefix 条件下で測る実験フレーム。
- **Budget-vs-tool-use trade-off**:budget を変えた際の tool call 精度低下を定量化。

## 評価
- 対象ワークロード: エージェント長セッション(system prompt 共有、ツール呼び出し)
- 精度劣化: 既存 policy の実運用劣化を可視化

## 注目度コメント
エージェント実運用観点で KV eviction policy を測る稀少論文。sglang v1.0.0 の radix cache + hicache 評価にも応用可能。
