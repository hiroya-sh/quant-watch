---
id: "2026-W52-038"
type: paper
title: "HD-ViT with ChainCIM: Co-Designing Neuro-Symbolic Vision Models and RRAM-eDRAM Compute-in-Memory"
url: "https://arxiv.org/abs/2612.27603"
discovered: "2026-12-21"
published: "2026-12-16"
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

**HD-ViT** (Vision Transformer + 階層型 Holographic Reduced Representation の side memory) と、**ChainCIM** (RRAM + eDRAM の fused compute-in-memory architecture) を co-design、few-shot edge learning + inference 向け。HD-ViT は pretrained ViT に階層 HRR side memory を結合、複数 backbone depth の feature を bind、support representation を class prototype に集約。CIFAR-100 / CUB-200 / Omniglot で final-layer linear probe と full fine-tune を上回る accuracy。

## 手法

- HRR (Holographic Reduced Representation) の binding/aggregation を vision backbone に結合、少数 shot での prototype 構築。
- ChainCIM: RRAM (NVM, weight 格納) + eDRAM (activation 格納) を fused、CIM 内積を bit-serial で実行。
- HW/model co-design で EDP 改善。

## 評価

- 対象モデル: ViT-B/16
- タスク: CIFAR-100 / CUB-200 / Omniglot few-shot
- 精度: session-averaged accuracy で baseline 上回る

## 注目度コメント

focus 外 HW/CIM 系。量子化そのものではないが、RRAM-eDRAM の compute-in-memory が weight footprint 削減の次世代候補として記録。
