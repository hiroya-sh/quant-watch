---
id: "2026-W49-044"
type: "github"
subtype: "library"
title: "NVIDIA/Megatron-LM: core_v0.20.1"
url: "https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.20.1"
discovered: "2026-11-30"
published: "2026-11-19"
repo: "NVIDIA/Megatron-LM"
release_tag: "core_v0.20.1"
models: []
architectures: [moe]
methods: []
tech: [moe-quant]
priority: "normal"
sources: [github]
status: "new"
related: []
---

## 日本語要約

**Mixture-of-Kittens (MoK) MoE backend** 追加 (#8210)。詳細は PR 本文待ちだが、Megatron-LM の MoE backend ラインナップに新しい選択肢。

## 量子化関連の変更点

- Mixture-of-Kittens MoE backend (#8210)

## 注目度コメント

training 側 MoE の進化は推論側の NVFP4/MXFP8 MoE 展開に先行する。
