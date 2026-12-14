---
id: "2026-W50-040"
type: paper
title: "Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization"
url: "https://arxiv.org/abs/2612.03270"
discovered: "2026-12-07"
published: "2026-12-02"
authors: [Ravi Dhiman]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [mixed-precision, ptq]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
mixed-precision PTQ の層ごと precision 選択には、各候補圧縮アクションが与えるダメージの surrogate が必要。本論文は pretrained network の **function space** で、各候補の actual quantization direction ΔW_{l,a} を logit Jacobian で propagate し、**first-order response J_l ΔW_{l,a} を Euclidean output 幾何** で測る。校正入力が固定された時点で label-independent な compression-direction sensitivity が得られる。

## 手法
- **Function-space sensitivity**:層出力の Jacobian で候補 ΔW を直接 propagate。
- **Label-independent**:校正だけで計算、ラベル不要。

## 評価
- 対象: mixed-precision bit-width 選択問題。
- 比較: 既存 proxy(HAWQ, fisher trace 等)。

## 注目度コメント
mixed-precision 割り当ての理論的根拠を提供。GPTQModel v7.14.0 の TASA / 本論文 / BAQ 系と並ぶ mixed-prec research trend。
