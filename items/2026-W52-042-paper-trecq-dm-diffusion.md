---
id: "2026-W52-042"
type: paper
title: "Beyond Local Reconstruction: Transition Reconstruction for Quantizing Diffusion Models"
url: "https://arxiv.org/abs/2612.23758"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [ptq, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

diffusion model の PTQ は従来 layer / block ごとに intermediate feature を local reconstruction target として復元する。だが推論時は reverse step 内で全 quantized operator が参加し、local error が subsequent computation に伝播して amplification する。**TRecQ-DM** は model-native reverse transition を直接 reconstruct する PTQ framework、Denoising Transition Reconstruction + 補助目的を複合。

## 手法

- Denoising Transition Reconstruction: 各 reverse step で `x_t → x_{t-1}` の transition 全体を reconstruction target。
- block-wise ではなく reverse step 単位で誤差を評価、cumulative error を抑制。

## 評価

- 対象モデル: Stable Diffusion 系 / DiT
- ビット幅: W4A8 / W4A4
- 精度劣化: local reconstruction PTQ baseline 比で FID / sample quality 改善

## 注目度コメント

diffusion LLM 系 (本週 W52-036 OVERTONE) と diffusion 画像 model 系の両方で量子化手法が同週に進む。focus 直接外だが、VLM + image generation pipeline の低負荷 serving に向けた基盤。
