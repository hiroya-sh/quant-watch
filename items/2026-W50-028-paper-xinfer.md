---
id: "2026-W50-028"
type: paper
title: "xInfer: Elastic Parallelism and Load Balancing for Long-Tail Offline LLM Inference"
url: "https://arxiv.org/abs/2612.05145"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Ao Sun, Yinghao Chen, Shiju Wang]
venue: "arXiv (cs.DC)"
models: []
architectures: [transformer]
methods: []
tech: []
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
offline LLM inference(batch 全体の完了時間を最適化、データキュレーション / モデル評価 / RL rollout が主用途)は long-tail な出力長で TP/DP 配置固定の engine が苦戦する。**xInfer は実行中に parallelism を elastic に組み替え、tail request を別配置へ migrate する load balancer** を提案。(I) KV cache 肥大による arithmetic intensity 低下、(II) tail request 1 本に全 batch が引きずられる問題を同時解決。

## 手法
- **Elastic parallelism**:TP/DP を runtime で再構成、tail/head を異なる layout で処理。
- **Live request migration**:走行中の request を別 pod へ移動。
- (詳細本文)。

## 評価
- 対象モデル / ワークロード: 大規模 batch offline(data curation, RL rollout)。
- スループット: whole-batch completion time を短縮。

## 注目度コメント
serving systems 系論文。量子化 focus には直結しないが、[[items/2026-W50-001-github-gptqmodel-v7140|GPTQModel v7.14.0]] 系の quantized モデルを batch で回す際の実運用スタックとして参考。
