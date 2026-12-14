---
id: "2026-W50-025"
type: paper
title: "RIHA: An RRAM-in-HBM Architecture for Capacity and Bandwidth Scaling in Long-Context LLM Inference"
url: "https://arxiv.org/abs/2612.07388"
discovered: "2026-12-07"
published: "2026-12-04"
authors: [Haoran Wang, Jie Ren, Nazek El-Atab]
venue: "arXiv (cs.AR)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, long-context-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
長文脈 LLM 推論で decode は全重み + 全過去 K/V の再読を必要とし、HBM の capacity wall と bandwidth wall を同時に越えられない。既存設計は "どちらか一方" に絞る(メモリ拡張 or 計算オフロード)。**RIHA は RRAM を HBM スタックに内蔵する architecture** で、両壁を同時突破する。RRAM セルが capacity(大容量不揮発)と in-memory compute(読み出し中に簡易計算)の両方を提供。

## 手法
- **RRAM-in-HBM スタック**:HBM die の中に RRAM 層を挿入、KV cache を RRAM 側に常駐。
- **Read-compute**:読み出し経路上で部分的な積和を実行し、HBM バンド幅を節約。
- (詳細は本文)。

## 評価
- 対象モデル: long-context LLM(具体名は本文)
- ビット幅: analog RRAM の精度制約下での議論
- スループット: capacity + bandwidth の両方をスケール

## 既存手法との差分
- GPU-replacement 系の ASIC(Groq / Cerebras 系)は capacity を拡張しない。
- 本論文は HBM 互換のドロップイン拡張を志向。

## 注目度コメント
HW アーキテクチャ論文。即時の engine 統合は無いが、長文脈で KV cache がボトルネック化する流れを HW 側で解決する系統の 1 本。
