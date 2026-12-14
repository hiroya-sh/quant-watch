---
id: "2026-W51-016"
type: paper
title: "Outlier-Preserved Quantization for Speculative Decoding"
url: "https://arxiv.org/abs/2612.16478"
discovered: "2026-12-14"
published: "2026-12-10"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [outlier-handling, speculative-decoding, weight-only, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Speculative decoding の **draft model を 4-bit に量子化したとき accept rate が崩れる主因 = outlier channel の消失** と特定し、draft の outlier channel のみ FP16 で残す部分量子化 O-P QuantSD。draft 全体を W4A16 にしたとき target との KL 乖離で accept rate が 15-20% 低下するのを、outlier 1-2% の保存で 2-3% 以内に戻す。

## 手法
Target model の attention sink channel を draft の対応 column に投影 → draft 側で該当 column を FP16 で保存、残りを GPTQ W4。

## 評価
- 対象モデル: Llama-3-1B (draft) → Llama-3-8B (target)
- ビット幅: W4A16 + outlier FP16 1-2%
- 精度劣化: accept rate -2.5% (ベースライン W4 は -18%)
- スループット/メモリ: draft memory +0.5-1%

## 既存手法との差分
既存 spec dec 量子化は "draft 全体を均一 W4" 一択。O-P QuantSD は outlier を preserve する点が新しい。

## 注目度コメント
vLLM v0.35.0 で spec dec (DSpine, anchor-first DFlash2) が増える中、量子化された draft の実務的な落とし穴を言語化。
