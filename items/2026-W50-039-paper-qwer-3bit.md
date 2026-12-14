---
id: "2026-W50-039"
type: paper
title: "QWER: Quantized Weights and Errors in Reasoning at Three Bits"
url: "https://arxiv.org/abs/2612.01177"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Minseok Shin]
venue: "arXiv (cs.LG)"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: [GPTQ]
tech: [low-bit-3, weight-only, calibration]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
3-bit weight 量子化は **reasoning モデルで魅力的**(推論コストが長 CoT に支配されるため)。先行研究は低ビットで精度劣化 + 出力長増加の 2 効果を報告。本論文は **Qwen3-4B-Thinking を自身の推論トレースで校正** して 3-bit GPTQ 化。AIME 2025(30 問 × 4 サンプル)で **77.5% → 55.0%**(22.5pt 低下、95% bootstrap interval 10.8pt)。どちらの効果(精度 vs 冗長)が支配的かを定量切り分け。

## 手法
- **Reasoning-trace calibration**:モデル自身の CoT を校正データに使う GPTQ 3-bit。
- **効果分解**:accuracy loss と length inflation の寄与を切り分け。

## 評価
- 対象モデル: Qwen3-4B-Thinking
- ビット幅: 3-bit
- 精度劣化: AIME 2025 で 77.5% → 55.0%(大幅低下)

## 注目度コメント
reasoning モデル特有の "3-bit は危ない" を実測した資料として貴重。4-bit 以下で reasoning model を量子化する際の baseline として参照。
