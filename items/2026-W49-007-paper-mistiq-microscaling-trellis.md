---
id: "2026-W49-007"
type: "paper"
title: "MiSTiQ: MicroScaling Trellis Quantization for Extreme KV Cache Compression"
url: "https://arxiv.org/abs/2611.21216"
discovered: "2026-11-30"
published: "2026-11-16"
authors: [Ofir Gordon, Lior Dikstein, Paul Balanca, Idan Achituve]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [MXFP4]
tech: [kv-cache-quant, low-bit-fp4, microscaling-formats, long-context-quant]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

KV cache 用の **codebook-based VQ の drop-in 代替**として、**trellis-coded storage と microscaling (MX) format を融合**した MiSTiQ を提案。codebook size の HW 制約を回避し、**attention を高精度 FP に戻さずに MX format 上で直接計算**できる極低 bit KV 圧縮。

## 手法

- trellis quantization + beam search で大 reconstruction space を小 codebook 無しで表現
- MX format (block-scaled) に直接出力 → attention を MX のまま実行
- codebook lookup を介さないため既存 LLM accelerator の dataflow と整合

## 評価

- 対象: long-context / 高並列度での KV cache 削減
- ビット幅: 極低 bit (sub-3 相当)
- attention 計算: MX format のままで FP 再構成不要

## 既存手法との差分

W47 TraceKV / W46 FlagRot の VQ 系 KV 圧縮と比較し、**codebook を持たず MX 形式で終わる**ため HW 親和性が高い。W47 MiSTiQ-like 方向の筆頭。

## 注目度コメント

**focus = kv-cache-quant** + MX format 融合。vLLM の NVFP4 KV path や TRT-LLM の NVFP4 KV cache と**直接繋げる可能性**がある抽象。W49 Gossamer (constant-budget) と layering 検討可能。
