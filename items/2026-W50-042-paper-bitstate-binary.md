---
id: "2026-W50-042"
type: paper
title: "BitState: Language Modeling with Binary Parameters and Discrete States"
url: "https://arxiv.org/abs/2612.01664"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Shiguang Wu, Quanming Yao]
venue: "arXiv (cs.LG)"
models: []
architectures: []
methods: []
tech: [low-bit-1bit]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
低ビット LLM は実数表現を残しつつ bit を減らすのが通常だが、BitState は **情報 bit を "学習された離散特徴 over finite discrete state"** として直接扱う autoregressive finite-state LM。binary token codebook + binary transition + binary head で、**全てのパラメータが厳密 1-bit**。連続非線形の近似すらない純粋な離散系。

## 手法
- **Finite-state 構造**:連続隠れ状態なし、有限状態空間を遷移。
- **Binary codebook + binary transition**:1-bit パラメータのみ。
- **Autoregressive**:従来 LM と同じ生成パラダイム。

## 評価
- 連続型 LM との perplexity 比較(規模は中小想定)。

## 注目度コメント
1-bit / ternary 系の研究(BitNet / 1.58 系)の延長。実用には遠いが "LM は何 bit で表現できるか" の下限研究として監視。
