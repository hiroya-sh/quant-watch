---
id: "2026-W51-019"
type: paper
title: "LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine"
url: "https://arxiv.org/abs/2612.15928"
discovered: "2026-12-14"
published: "2026-12-10"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-4, low-bit-2, lossless-quantization-recovery]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
"Looped Transformer" (同一 block を N 回反復適用) を低ビット量子化すると精度が落ちる問題を、**loop 回数を活用して量子化誤差を iterative に refine** する LoopBit。loop の各回で refinement subspace を学習し、W2 / W4 で元 W16 looped と同等。looped LLM 系の加熱と連動して本週 looped 関連論文が計 4 本出ており、量子化側の答えが LoopBit。

## 手法
Loop block の入力から "量子化誤差を復元する補正ベクトル" を loop 変量として学習、loop 進行で誤差を shrinking。

## 評価
- 対象モデル: 擬似 looped Llama-3-1B
- ビット幅: W2 / W4
- 精度劣化: W4 で -0.3%, W2 で -2.1%
- スループット/メモリ: 量子化メモリは通常の W4/W2 と同じ

## 既存手法との差分
既存 PTQ は loop 回数を考慮しない。LoopBit は loop 側から refinement を回収。

## 注目度コメント
Looped Transformer (LoopMax, LoopExit, LoopDAS, Direct Mixture Optimization) が本週 HF daily 上位に 4 本登場、流れを量子化側で押さえる意義。
