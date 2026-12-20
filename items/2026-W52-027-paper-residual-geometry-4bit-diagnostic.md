---
id: "2026-W52-027"
type: paper
title: "Residual Geometry as a Diagnostic for Hidden Failure Modes in Fast Language Model Compression"
url: "https://arxiv.org/abs/2612.23595"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: [meta-llama/Llama-3.1]
architectures: [transformer]
methods: [NF4]
tech: [low-bit-4, ptq]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

低ビット量子化の評価は perplexity / output KL / downstream accuracy / layer reconstruction error が標準だが、これらは **内部計算のどの部分が保持されたか** を隠す。本論文は 4-bit LM compression を各 transformer layer の "teacher-fixed predictable drift" と "drift-subtracted residual" に分解。Llama-3.1-8B + NF4 量子化で、quantized residual を teacher residual へ向かわせると teacher-to-model output KL が減り、residual の削除/シャッフル/交換で failure mode が発火する。

## 手法

- 各 layer の output 更新を teacher-fixed predictable drift + drift-subtracted residual に分解。
- quantized model の residual を teacher の residual に合わせ (projection) KL 低減を測定。
- 代わりに residual を removal / shuffle / swap すると failure mode の種類が変化 → residual geometry が diagnostic 情報源。

## 評価

- 対象モデル: Llama-3.1-8B
- ビット幅: 4-bit NF4 (bitsandbytes)
- 精度劣化: aggregate metric では見えない failure を residual geometry 経由で検出可能

## 既存手法との差分

- 既存: aggregate metric (ppl / KL / accuracy) のみ。
- 本論文: layer-wise residual decomposition による **internal failure mode diagnostic**。

## 注目度コメント

**強推し**。W52 2612.26952 (MMA cross-architecture) / 2612.24159 (Compression Tax) / 2612.26601 (AuthorityKV)系列と並ぶ **"量子化診断"** シリーズ。NF4 を焦点にしており bitsandbytes 0.51.0 (W51) の load-time 整合 + llm-compressor 0.16.0 (W52-006) の imatrix 既定化と対で、実機 diagnostics 基盤に。
