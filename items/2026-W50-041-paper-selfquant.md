---
id: "2026-W50-041"
type: paper
title: "SelfQuant: How Language Models Quantize Themselves Under a Fixed Memory Budget"
url: "https://arxiv.org/abs/2611.40586"
discovered: "2026-12-07"
published: "2026-11-30"
authors: [Linghua Zhang, Yunhe Li]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [mixed-precision, calibration-free]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
最近の LLM 量子化は外部の coding agent や frontier teacher に依存することがある。本論文は **"自分より強いモデルや API、ラベルを一切使わず、モデルが自分自身を圧縮できるか"** を問う。SelfQuant は frozen BF16 モデルを唯一の intelligence として使い、**8 個の独立セッションが per generation で自身の重みを測定 → tool を使ってプログラムを書き、mixed-precision 量子化を返す**。校正・教師・API なしでの fixed-budget self-quantization。

## 手法
- **Self-measurement**:frozen BF16 モデルが自身の重みを "測る"(複数セッション)。
- **Program synthesis loop**:量子化ロジックを自分で書き返す。
- **Fixed memory budget**:budget を与え、その中で mixed-precision を自己決定。

## 評価
- 対象: LLM 自身の量子化(モデル依存)
- memory budget 設定下での accuracy。

## 注目度コメント
Calibration-free 系の novel approach。GPTQModel SINQ(calibration-free)と対になる "外部依存ゼロ" 研究。実用性より研究的面白さが主。
