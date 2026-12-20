---
id: "2026-W52-028"
type: paper
title: "Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs"
url: "https://arxiv.org/abs/2612.27979"
discovered: "2026-12-21"
published: "2026-12-17"
authors: []
venue: "arxiv"
models: []
architectures: [hybrid, mamba, linear-attention]
methods: []
tech: [kv-cache-quant, latent-compaction, mixed-precision]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

Hybrid LLM (Attention + Recurrent 層) は KV cache メモリを recurrent 層で代替するが、fixed-size recurrent state は大 batch 時に依然大きなメモリ消費と帯域トラフィックを生む。state が instantaneous に low-rank でも、**dominant subspace が時間方向に drift するため fixed / periodic refresh ベースの圧縮基底は精度を保てない**。本論文は **ReBasis**: training-free で各 token ごとに evolving subspace を tracked する低ランク recurrent state 圧縮手法を提案、compressed state のみを使って追跡。

## 手法

- 各 token 時刻で compressed recurrent state から現在 subspace を復元、新しい dominant direction を online で追加。
- 古い basis direction は eigenvalue 閾値で drop、rank bound を維持。
- training-free (任意の pretrained hybrid LLM に即適用)。

## 評価

- 対象モデル: Jamba / Nemotron / Zamba 系 hybrid LLM
- ビット幅: state は low-rank (ビット量子化は直交)
- スループット/メモリ: fixed basis / periodic refresh 比で精度保持 + メモリ削減

## 既存手法との差分

- 既存 fixed basis: 学習時固定 or 定期 refresh、subspace drift で精度低下。
- ReBasis: **online eigen-subspace tracking** で drift に追従。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` の **hybrid 版応答**。Megatron-LM core_v0.21.0 (W52-003) の KDA + GLM-style two-stage gates と対で、hybrid LLM の recurrent state 圧縮が training 側と inference 側で同週に進む。W52 2612.28848 Kwen (Qwen → KDA fixed-state recurrence) + 2612.25687 (Selective Memory Linear Attention) と合わせて hybrid / linear-attention state 管理 3 本同時着地。
