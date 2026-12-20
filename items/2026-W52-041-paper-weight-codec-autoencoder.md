---
id: "2026-W52-041"
type: paper
title: "Asymmetric 2D Transform-Coding Autoencoders for Low-Compute LLM Weight Compression"
url: "https://arxiv.org/abs/2612.23087"
discovered: "2026-12-21"
published: "2026-12-13"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

LLM weight を学習済み autoencoder で圧縮すれば、per-layer codebook や重い matrix factorization の代わりに単一の tiny codec で済む。しかし素朴な weight autoencoder には 2 つのバリア: (1) FP16 の 2x latent reduction で情報理論的に SNR ~3.01 dB で頭打ち (LLM weight tile は自然画像のような low-pass でなく locally near-white)、(2) 標準 Conv2d/ConvTranspose2d codec が per weight に 100s MAC を要する。本論文は asymmetric 2D transform-coding autoencoder で両バリアを回避。

## 手法

- Low-bitrate 向けの dyadic transform (wavelet-like) で encoding、decoding は asymmetric に lightweight。
- entropy coding 同梱で bit-exact ではないが high-quality 復元。
- weight tile の統計 (near-white) に合わせた transform 設計。

## 評価

- 対象モデル: Llama / Mistral 系
- ビット幅: effective 2-4 bit
- 精度劣化: GPTQ / AWQ 近似、per-layer codebook なしで一体型 codec で代替

## 注目度コメント

GPTQModel v7.15.0 (W52-002) の FITQ/FTQ trellis format、Page Parcels (W52-025) の lossless codec と並ぶ "weight codec revolution" の 1 軸。実運用で vLLM/TRT-LLM に compressed-tensors (W52-005) 経由で載るかが焦点。
