---
id: "2026-W50-047"
type: paper
title: "Noise Is Cheap, Truncation Is Not: Retraining-Free Compression and Edge Deployment of a Transformer-to-Gradient-Boosting Emergency Triage Model under a Non-Inferiority Rule"
url: "https://arxiv.org/abs/2612.04455"
discovered: "2026-12-07"
published: "2026-12-02"
authors: [Mohammed Berrajaa, Daniel Balouek, Slim Hammadi]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [ptq]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
clinical NLP モデルの retraining-free 圧縮を **non-inferiority rule 下** で評価。FlauBERT + XGBoost の緊急トリアージモデルに対し **10 種類の retraining-free 圧縮構成** を accuracy-equivalence 観点で比較し、noise(量子化)は安く truncation(構造削減)は高いと結論付け。精度と同時に latency / memory / energy も測定する clinical 評価論文として貴重。

## 手法
- **10 configuration 比較**:量子化レベル × truncation × パイプライン構成。
- **Non-inferiority testing**:statistical equivalence(not just mean 比較)。

## 評価
- 対象モデル: FlauBERT + XGBoost
- 評価軸: accuracy + latency + memory + energy
- モード: 10 configurations

## 注目度コメント
臨床 NLP 分野での量子化実運用評価。病院 HW 制約下の量子化の良い例。
