---
id: "2026-W49-034"
type: "paper"
title: "CertiSum: Bitwise-Identical MXFP4 Training Across Platforms and Parallelism Layouts"
url: "https://arxiv.org/abs/2611.21584"
discovered: "2026-11-30"
published: "2026-11-16"
authors: [Steve Rhyner, Yubo Gao, Stefan de Lasa]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [MXFP4, CertiSum]
tech: [mixed-precision, low-bit-fp4, microscaling-formats]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

MXFP4 training は parallelism layout や GPU vendor で結果が bit 単位で変わり、debug/audit が困難。CertiSum は **FP32 accumulate 中の "常に exact" な部分**を certify し、残りだけ再計算して **bitwise invariant** を達成。

## 注目度コメント

W47 FP4 Pretraining (rare facts) / W46 Loss Parity ≠ Quality Parity の **再現性問題**を bit 単位で解く。企業の training audit や regression 検出に直接使える。
