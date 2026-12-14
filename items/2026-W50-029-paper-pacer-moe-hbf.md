---
id: "2026-W50-029"
type: paper
title: "PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching"
url: "https://arxiv.org/abs/2612.02987"
discovered: "2026-12-07"
published: "2026-12-02"
authors: [Geraldo F. Oliveira, Ahmet Caner Yüzügüler, Renzo Andri]
venue: "arXiv (cs.AR)"
models: []
architectures: [moe]
methods: []
tech: [moe-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
frontier MoE LLM の重みは現代アクセラレータの on-package メモリを超えており、**High Bandwidth Flash (HBF、HBM 形状の NAND flash)** で capacity を補う構想が進行中。しかし MoE の sparse / dynamic expert 選択は demand-driven HBF controller で性能が出ない。**PACER は resource-aware prefetch + cache** で HBF の帯域を最大限 MoE に寄与させる。既存 MoE offloading 系の prefetch を HBF の帯域制約に適合させた新コントローラ。

## 手法
- **Resource-aware expert prefetch**:expert 使用履歴 + routing 分布 + HBF チャネル空き状況を考慮して先読み。
- **Adaptive expert caching**:頻度と再利用距離に基づく LRU + popularity hybrid。
- (詳細本文)。

## 評価
- 対象モデル: frontier MoE
- スループット: HBF 単独より expert hit rate を改善、prefetch miss 時のレイテンシを隠蔽。

## 注目度コメント
Hiroya focus **moe-quant** 周辺の MoE serving 側論文。MoE 量子化(MoEQuant)と組み合わせて HBF に載せるシナリオの先駆的研究。
