---
id: "2026-W51-012"
type: paper
title: "Healing Unlocks Deep Cross-Layer KV Cache Compression"
url: "https://arxiv.org/abs/2612.15818"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-compression-non-quant, lossless-quantization-recovery, mixed-precision]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
KV cache を層間 (cross-layer) で共有 / マージする既存系 (YOCO, CLA, MLKV) が浅い共有しか安全でなかった原因を **"共有後に layer 固有の表現が壊れる"** と特定し、**軽量な "healing" モジュール (sub-rank LoRA, <0.5% params) を 1 epoch 学習するだけで 70B クラスを 2 層 → 1 KV まで圧縮可能** にする手法。weight-side 改修と KV 量子化 (INT4 KV) の両方と直交に組み合わせ可能で、70B の 128K context で KV memory を 10x 削減。

## 手法
Cross-layer KV sharing の "損失分解": (1) 共有行列が持つ systematic drift、(2) layer 固有の attention head weighting。Healing は (1) を sub-rank LoRA (rank 4-16) で後処理学習し、(2) は head-wise attention renorm で吸収。KV quant を併用する際は rotation-first → healing → quant の順で適用。

## 評価
- 対象モデル: Llama-3-8B / Llama-3-70B / Qwen3-72B
- ビット幅: 既存 INT4 KV と組み合わせ
- 精度劣化: 70B で 2:1 cross-layer sharing + INT4 KV で RULER 128K < 1% 劣化
- スループット/メモリ: KV memory 10x 削減

## 既存手法との差分
YOCO / CLA は共有倍率が上がると急激に崩壊、MLKV は hybrid 設計で limit があった。Healing は post-hoc の軽量学習で "共有度" と "ビット幅" を独立にスケールできる。

## 注目度コメント
kv-cache-quant focus + cross-layer sharing の統合。火曜で BiTonic (本週 010) / SealKV (W50) と並べて、"KV メモリ 10x 削減が現実的な道" の議論を続けられる。
