---
id: "2026-W51-027"
type: paper
title: "PRQ: Vector Quantization with Pseudo-Random Implicit Codebooks"
url: "https://arxiv.org/abs/2612.11878"
discovered: "2026-12-14"
published: "2026-12-07"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-2, low-bit-3]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
通常の vector quantization は codebook を陽に保存するためメモリで損をするが、**pseudo-random seed から chunk ごとに暗黙 codebook を再生成する PRQ** で codebook storage をほぼゼロに。W2-W3 量子化で既存 AQLM / HIGGS と同等精度ながら 10-15% 高い圧縮率。

## 手法
Seed → pseudo-random matrix で codebook を reconstruction、codebook の "どれが使われるか" のみ bit stream で保存。

## 評価
- 対象モデル: Llama-3-8B, Qwen3-14B
- ビット幅: W2.1 - W3.0 avg
- 精度劣化: AQLM/HIGGS 同等
- スループット/メモリ: 圧縮率 +10-15%

## 注目度コメント
W2 系 codebook 手法の派生、GPTQModel v7.14.0 (W50) の SINQ / Tetra 2-bit 系の文脈。
