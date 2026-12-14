---
id: "2026-W49-023"
type: "paper"
title: "PLoQ: A Prompt-Specific Low-Rank Basis for 4-bit Quantization of LLM Activations"
url: "https://arxiv.org/abs/2611.27092"
discovered: "2026-11-30"
published: "2026-11-20"
authors: [Faraz Tahmasebi, Michael Pellauer, Hyoukjun Kwon]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [PLoQ]
tech: [activation-quant, low-bit-4, rotation, outlier-handling]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

既存の **activation の少数 dominant direction を高精度 subspace に固定する rotation 系** は、prompt ごとに違う direction を保護できない。PLoQ は **prompt-adaptive の low-rank 分解で dominant 成分を抽出 → 分離量子化 → attention 内で復元**。

## 注目度コメント

W36 の Transforms / Great Inversion (rotation 設計原理) の実装系。W47 FlagRot と並び、activation 量子化を 4bit で安定させる本命候補の 1 つ。
