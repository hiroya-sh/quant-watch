---
id: "2026-W51-022"
type: paper
title: "Shortening Reasoning Traces in Quantized Models via Risk-Adaptive Probe Scheduling"
url: "https://arxiv.org/abs/2612.12491"
discovered: "2026-12-14"
published: "2026-12-08"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [reasoning-aware-compression]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
量子化後に reasoning trace が伸びる問題を **"probe (間欠的に full-precision で 1 step 走らせる保険)" の risk-adaptive スケジュール**で短縮。Think budget (本週 021) より reactive。pass@1 を落とさず trace 長 30-45% 減。

## 手法
量子化中に出力が drift するリスクを online 推定し、閾値以上で 1 token だけ full-precision probe を挿入 → trace 短縮。

## 評価
- 対象モデル: Qwen3-Reasoner-7B
- ビット幅: W4A4
- 精度劣化: pass@1 保存
- スループット/メモリ: trace 長 -30-45%

## 注目度コメント
本週 021 と対。両方が "量子化 reasoning の出力長問題" に別アプローチで取り組んだ同時着地。
