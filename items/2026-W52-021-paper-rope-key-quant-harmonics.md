---
id: "2026-W52-021"
type: paper
title: "Predictable Output Harmonics When Key Quantization Breaks RoPE Shift Invariance"
url: "https://arxiv.org/abs/2612.27635"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, pre-rope-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

Rotary Position Embedding (RoPE) は exact arithmetic では attention を global position shift に対し不変化する。本論文は **key quantization がこの shift invariance を数学的に予測可能な形で破り**、language model の logit に構造化された harmonics を生成すると示す。spectral selection rule は quantizer symmetry で決まり、bit width ではない (重要)。harmonic migration / phase evolution / selective cancellation を予測、8 LM (4 family, 0.6B-7B) + 4 input domain で実験確認。

## 手法

- RoPE が per-dim の 2D rotation として attention を shift-invariant 化する機構を仕様化。
- 量子化 (NF4 / INT4 / GPTQ / round-to-nearest) が per-dim symmetry をどう破るかを case-by-case に導出。
- quantizer 内部の symmetry class から spectral selection rule を導出 (bit width は 2 次要素)。
- 予測 harmonic を実モデルの logit で観測、cancellation / migration を確認。

## 評価

- 対象モデル: 8 LM (4 family: Llama, Mistral, Qwen, Gemma 想定), 0.6B-7B
- ビット幅: INT4 / NF4 系の key quantization
- 精度劣化: harmonic は精度劣化の "signature" であり、quantizer 対称性で予測可能

## 既存手法との差分

- 既存: KV 量子化の精度劣化は "random noise" として扱う。
- 本論文: **決定的に予測可能な harmonic** であり、quantizer の対称性設計で選択的に消せる = 設計変数として新規。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` の **理論的下支え**。2612.22714 (DEFECT) が query-calibrated allocation、本論文が quantizer symmetry から harmonic 選択、2612.27765 (AOD) が append-observational 評価、2612.28330 (FaithKV) が cross-model faithfulness と、本週の KV 量子化 4 本は **"KV 量子化を実用化する設計原理"** の相互補完パッケージ。llama.cpp b13415 (TurboQuant 着地) / TRT-LLM rc7 (TurboQuant cold-page fractional) の engine 側拡散と並行、設計原理が engine 実装に流れ込む。
