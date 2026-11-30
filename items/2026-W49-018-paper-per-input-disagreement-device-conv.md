---
id: "2026-W49-018"
type: "paper"
title: "One Checkpoint, Four Converters: Per Input Disagreement After On-Device Conversion and a Probe Set That Catches It"
url: "https://arxiv.org/abs/2611.29661"
discovered: "2026-11-30"
published: "2026-11-22"
authors: [Sharven Rane]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, activation-quant, low-bit-8, calibration]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

同じ ckpt を ExecuTorch / LiteRT / ONNX Runtime / TensorRT で変換。FP32 変換は 34/34 で top-1 を完全再現、**INT8 変換は accuracy が揃っても req 単位では決定が flip** することを 7,854 image + 1,938 sentence で定量化。

## 注目度コメント

W49-003 (Exact on Paper / Serving Shortcuts) と同じ著者による on-device 版。INT8 検討時に "accuracy 保持 ≠ per-input 再現" を示す、配布前の probe set の設計指針。
