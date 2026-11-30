---
id: "2026-W49-015"
type: "paper"
title: "ReQOR: Operator-Discrepancy Subspace Repair for Quantization-Conditioned Backdoors in Large Language Models"
url: "https://arxiv.org/abs/2611.32755"
discovered: "2026-11-30"
published: "2026-11-24"
authors: [Wonjune Seo, Minkyung Park, Saerom Park]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, lossless-quantization-recovery]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

量子化で発火する **Quantization-Conditioned Backdoor (QCB)** を、**module-local な operator discrepancy の subspace 修復**として定式化。configuration 選択や iterative optimization に頼らず、どの量子化変化を直すべきかを明示的に特定する防御。

## 注目度コメント

W47 Backdoor-via-Quant 系論文の防御版。供給チェーン (HF 配布 quant ckpt) の安全性議論で参照できる。量子化配布モデルの運用を考える立場として重要な補助線。
