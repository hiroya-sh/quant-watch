---
id: "2026-W51-023"
type: paper
title: "How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination"
url: "https://arxiv.org/abs/2612.11997"
discovered: "2026-12-14"
published: "2026-12-07"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [reasoning-aware-compression, kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
KV 圧縮 / 量子化 / pruning が long CoT に与える壊れ方を **3 類型 (collapse: 重要トークン消失, dilation: 冗長化, non-termination: EOS 到達失敗)** に分解し、どの圧縮戦略がどの類型を起こすかマップ化。量子化は dilation、eviction は collapse、pruning は non-termination を起こしやすい。

## 手法
各圧縮軸に対して 3 類型の失敗率を定量し、CoT 長 × 圧縮度のヒートマップを提示。

## 評価
- 対象モデル: Qwen3-Reasoner / DeepSeek-R1
- ビット幅: 既存 INT4/INT3 KV、各種 eviction、magnitude pruning
- 精度劣化: 3 類型に分解された形で提示
- スループット/メモリ: n/a (診断論文)

## 注目度コメント
本週 021 / 022 / 本論文 の "量子化 reasoning の壊れ方" 3 本セット。フレームワークとして診断的に最も汎用。
