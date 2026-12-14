---
id: "2026-W50-036"
type: paper
title: "RAVEL-KV: Request-Level Analysis of Violation Events in KV-Cache Compression"
url: "https://arxiv.org/abs/2611.39925"
discovered: "2026-12-07"
published: "2026-11-29"
authors: [Saim Rehman, Muhammad Shafique]
venue: "arXiv (cs.LG)"
models: [mistralai/Mistral]
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
KV 圧縮の論文は task 平均スコアで性能を議論しがちだが、**average は request-level failure を隠す**。RAVEL-KV は **27,951 Mistral-7B-Instruct v0.2 生成を 1,331 LongBench request × 9 task × 4 圧縮機構 × 5 budget で controlled 評価**。FullKV-relative quality-loss 許容 0.10 の下で 16.26% の request が許容超過を起こす事を実測。圧縮の "request level 信頼性" を初めて体系的に測った貢献。

## 手法
- **Request-level violation 定義**:FullKV 比で loss 0.10 以上を violation と定義。
- **Controlled 大規模評価**:27,951 generations × 9 tasks × 4 mechanisms × 5 budgets。

## 評価
- 対象モデル: Mistral-7B-Instruct v0.2
- 圧縮機構: 4 種類(abstract 内では未詳細化)
- Budget: 5 段階

## 注目度コメント
[[items/2026-W50-032-paper-alignkv|AlignKV]] と対になる "評価側" の論文。火曜定例で KV 圧縮の実運用信頼性を議論する際の base。
