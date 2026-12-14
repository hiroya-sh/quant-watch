---
id: "2026-W49-016"
type: "paper"
title: "HiCal: Offline Calibration for Hierarchical Scale Encoding in Accurate HiF4 Quantization"
url: "https://arxiv.org/abs/2611.32624"
discovered: "2026-11-30"
published: "2026-11-24"
authors: [Zhiyuan Zhang, Yanzhao Li, Hui Dong]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [HiF4]
tech: [calibration, low-bit-fp4, block-wise, microscaling-formats]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

HiF4 (global E6M2 scale + 2 段 binary scale extension) の **offline calibration**。固定の rounding rule / 閾値を統計量から再最適化し、scale 表現を改善。W27 以降の **HiF4** を W49 で further tune した系統。

## 注目度コメント

W47 SoScale 系の HiF4 版。NVFP4/MXFP4 と並べて format ごとに scale 選択の自動化が進んでいる流れ。W49-001 (MXFP4 Complementary PTQ) と layering 可能。
