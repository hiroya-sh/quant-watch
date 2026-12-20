---
id: "2026-W52-036"
type: paper
title: "OVERTONE: Decoupling Block-Diffusion Proposals from Evolving Autoregressive Backbones"
url: "https://arxiv.org/abs/2612.25785"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [diffusion-llm-quant, speculative-decoding]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

full-weight block-diffusion への変換は各 AR backbone を書き換え、target 分布・tokens/round・cost/round を絡める。Overtone は **frozen AR parent に 0.3% 未満のパラメータを追加した block-diffusion proposal stream**、full-depth bidirectional adapter が commit state を読み (書かない)、lightweight recurrent sampler が block 内 token を coupling。parent は draft token を全て verify (target 分布を exact 保持)、teacher としても機能、学習は prompt のみで時間時間級。

## 手法

- AR backbone は freeze、block-diffusion proposal network を <0.3% param で追加。
- bidirectional adapter が committed state を read-only で使用、lightweight recurrent sampler で block 内 coupling。
- AR parent が各 draft token を verify (AR speculative decoding 構造、exact 分布保存)。

## 評価

- 対象モデル: Llama / Qwen AR backbone
- ビット幅: full precision
- スループット: tokens/round の向上、quality 保持

## 注目度コメント

focus tech `diffusion-llm-quant` の **AR ↔ block-diffusion 橋渡し**。量子化本体ではないが、AR backbone に diffusion proposer を接続する低負荷 recipe は量子化配布モデルへの augment として実用価値。
