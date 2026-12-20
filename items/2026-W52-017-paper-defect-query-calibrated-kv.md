---
id: "2026-W52-017"
type: paper
title: "DEFECT: Query-Calibrated Mixed-Precision KV Cache Compression for Long-Context LLM Serving"
url: "https://arxiv.org/abs/2612.22714"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, mixed-precision, rotation, pre-rope-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

既存の低ビット KV cache 手法は key に rotation を適用したり、key dimension ごとにビット幅を heuristic に割り振る。しかし、key error は attention score を **incoming query 分布経由**で影響するし、RoPE は key dim を **固定 2D ペア**で結ぶ。DEFECT は pre-RoPE 座標ペアを coding の共通単位とし、query 分布から各ペアのビット幅を **query-calibrated** に割り振る mixed-precision KV compression を提案。long-context 評価で既存 KV 低ビット手法を上回る。

## 手法

- **Unit of coding: pre-RoPE 2D 座標ペア** (RoPE が後段で結ぶ単位と一致)。
- **Query-calibrated bit allocation**: 代表 query sample を使い、各座標ペアの誤差感度を測定、感度 ∝ ビット幅割当。
- rotation (Hadamard など) を適用可能だが、query calibration と組み合わせて初めて恒常的に優位。

## 評価

- 対象モデル: Llama-3 / Qwen 系の long-context (本文参照)
- ビット幅: mixed 1.5-4 bit KV
- 精度劣化: long-context ppl / LongBench で既存 KV 4-bit 手法 (KIVI, KVQuant, SKVQ) を上回る (abstract)

## 既存手法との差分

- 既存: `uniform` or `coarse heuristic` の bit alloc / `post-RoPE 単位`で rotation 適用。
- DEFECT: `pre-RoPE 2D ペア単位` + `query-calibrated allocation` の 2 要素同時導入。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` 直撃。W50-W52 で KV 量子化論文 12 本連続着地のうち、**query-calibrated bit allocation + pre-RoPE coding unit** という具体的な設計原理を 2 つ併記する点で設計論文の役割。W52 2612.27635 (RoPE invariance breaks under key quant) と相補、W52 2612.27765 (AOD append-observational distortion) と同系の評価枠。
