---
id: "2026-W51-030"
type: paper
title: "VoxNexus-MT-0.6B: Compact Multilingual Translation from Structural Compression to Ultra-Low Bits"
url: "https://arxiv.org/abs/2612.13263"
discovered: "2026-12-14"
published: "2026-12-08"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [low-bit-2, weight-only]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
0.6B の多言語翻訳モデル VoxNexus-MT を **structural pruning + W2 量子化** で 0.12B 相当まで圧縮。モバイル翻訳向け。W2 で BLEU -0.5 以内、推論時 memory 0.4GB。

## 手法
Structured pruning → distillation → GPTQ W2 の 3 段。

## 評価
- 対象モデル: VoxNexus-MT-0.6B
- ビット幅: W2 (structural compress 後)
- 精度劣化: BLEU -0.5
- スループット/メモリ: 0.4GB memory

## 注目度コメント
"モバイル向け超小型 LLM" + 超低ビットの統合、分類の広がり。
