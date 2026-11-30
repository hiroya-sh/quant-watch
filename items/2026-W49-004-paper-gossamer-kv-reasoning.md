---
id: "2026-W49-004"
type: "paper"
title: "Gossamer: A Utility-Driven Architecture for Constant-Budget KV Cache Compression in Reasoning LLMs"
url: "https://arxiv.org/abs/2611.29497"
discovered: "2026-11-30"
published: "2026-11-22"
authors: [Feng Cheng, Cong Guo, Junyao Zhang, Haoxuan Shan]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-eviction, reasoning-aware-compression, long-context-quant]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

reasoning LLM の KV cache 圧縮を algorithm/system/hardware に跨る統一 utility 関数で選ぶ **Gossamer** を提案。従来の quantization/eviction を「どの token にどの action を当てるか」の動的選択に変換し、**定数 budget のまま reasoning 品質を保つ**。

## 手法

- utility-based action framework: eviction / quantize / keep をトークン単位でスコア化
- 定数 budget 制約を保ちつつ reasoning 中の KV バンド幅と容量を同時削減
- HW モデル上で memory traffic と capacity を同時に満たすようスケジュール

## 評価

- 対象モデル: reasoning LLM (詳細 bench は本文)
- 比較: 既存 quantization-only / eviction-only
- 主結果: 定数 budget での reasoning 品質保持と system efficiency の両立

## 既存手法との差分

W36 SemKV (quality cliff) や W46 FlagRot/DepthGraft の reasoning-aware eviction の延長で、「algorithm だけ」ではなく **system/hardware 層まで降りた KV 圧縮 architecture**。

## 注目度コメント

**focus = kv-cache-quant** 直撃。W47 TraceKV (reasoning VLM) / W46 Faithfulness-Is-Not-Free と合わせ、**reasoning 用途の KV 圧縮では quantize 単独ではなく utility 設計が本流**になりつつある。
