---
id: "2026-W52-033"
type: paper
title: "ConciseQuant: Suppressing Redundant Reflection in Post-Training Quantization for Reasoning Models"
url: "https://arxiv.org/abs/2612.24291"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [ptq, reasoning-aware-compression, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

低ビット量子化は reasoning model が "overthink" する副作用を起こすことがあり、モデルは内部で正解を得ているのに thinking delimiter を出す前に generation budget を使い切る。ConciseQuant は全オフラインの PTQ framework で、推論グラフ / ビット割当 / decoding policy を変えずに **redundant reflection** を抑制する。無差別の reconsideration 抑制は正当な self-correction を潰すリスクがあるため、full-precision model を同じ prefix で reference として使い、余分な reflection のみ penalize。

## 手法

- 同 prefix で full-precision model を reference、量子化モデルの余計な reconsideration を識別。
- 量子化重みの部分更新 (offline) で reconsideration 傾向を suppress、self-correction は保存。
- inference graph / bit allocation / decoding policy 無変更 = 既存 serving infra そのまま。

## 評価

- 対象モデル: Qwen3-Reasoning / DeepSeek-R1 系 reasoning model
- ビット幅: W4A16
- 精度劣化: generation length 削減 + pass@1 維持 (本文)

## 注目度コメント

focus 外だが、W51 Think Budget / W51 Shortening Reasoning / W51 Compression Breaks CoT の 3 本連続着地に続く "量子化 × reasoning" の継続。W52 2612.24385 SALTQ と対で "量子化と reasoning の相互作用" の 2 軸研究が続く。
