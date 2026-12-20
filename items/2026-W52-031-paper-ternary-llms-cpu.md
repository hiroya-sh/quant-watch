---
id: "2026-W52-031"
type: paper
title: "Exploring Hardware Support for Ternary LLMs in CPUs"
url: "https://arxiv.org/abs/2612.25365"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-1bit]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

ternary LLM (-1,0,1 ≈ 1.58bit) は weight footprint 削減で最もアグレッシブな量子化。既存提案は FPGA/ASIC 向けが多いが、本論文は **汎用 CPU のネイティブ命令** (AVX-512 VNNI, ARM SVE2 等) を使った ternary 加速を体系的に調査、既存 CPU で ternary を活かす dispatch パス候補を提示。

## 手法

- AVX-512 VNNI の 8-bit dot product、ARM SVE2 の 8-bit matmul 命令を ternary 操作にマッピング。
- bit-packing (4 ternary per byte) と decode-on-the-fly の trade-off。
- cache / NUMA の影響を含む end-to-end benchmark。

## 評価

- 対象モデル: BitNet-1.58B 系 ternary LLM
- ビット幅: 1.58bit (ternary)
- スループット: 既存 FP16 CPU 推論比で高速化 (本文)

## 注目度コメント

focus 外だが、BitNet 系の ternary が CPU で実用になれば edge LLM の 1 分岐として監視対象。W50 の GPTQModel v7.14.0 の TurboQuant runtime や W52-002 v7.15.0 の FITQ (1-6bit trellis) と合わせて、超低ビットの量子化基盤が広がる。
