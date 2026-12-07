---
id: "2026-W50-012"
type: paper
title: "CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization"
url: "https://arxiv.org/abs/2612.04850"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Hongyaoxing Gu, Keke Li, Zhuoyuan Wu, Hengrui Ma]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: [NVFP4, MXFP4]
tech: [low-bit-fp4, ptq, weight-only, calibration]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
MXFP4 の E8M0 スケール、NVFP4 の E4M3+FP32 スケール混合に対する PTQ 最適化は、**「スケールを変えると code の境界が動き、code が動くと最適なスケールも動く」という交互依存で解けない**ことが知られている。CHALICE はこれを **1 つの frozen quadratic objective(layer 出力)で、codes / stored scales / global multiplier を同時最適化** するフレームワーク。候補を各種 PTQ(RTN, GPTQ 等)が生成し、CHALICE が 1 つの受理基準で評価。**global multiplier は候補ごとに closed-form で解け、incremental verifier が候補のスコアを layer 全体ではなく "移動 support の自乗オーダー" で正確に計算**する。coupled sweep を通じて複数候補を 1 round で評価可能。対称/非対称校正どちらにも対応。

## 手法
- **1 frozen quadratic objective**:層出力 (layer output) の二乗誤差を 1 度固定し、以降の最適化はすべてこれに帰着。
- **Candidate generation / Acceptance 分離**:生成は既存 PTQ(GPTQ/RTN 等)、評価は CHALICE。
- **Closed-form global multiplier**:候補ごとに FP32 multiplier(NVFP4 の)を解析解。
- **Incremental verifier**:候補の "move support" サイズの自乗オーダーで exact score を計算 → 低コストで候補評価。
- **Coupled sweep**:code と scale を同時に小さなスイープで最適化。
- 対称 / 非対称両方の校正設定で動作。

## 評価
- 対象モデル: 複数 LLM(abstract 内で詳細は明記されないが FP4 PTQ 標準セットと想定)
- ビット幅: 4-bit MXFP4 / NVFP4
- 精度劣化: 既存 PTQ 候補生成に対する strict な評価で優位(abstract のメッセージ)
- スループット: 推論側不変、PTQ の校正時間のみ変動

## 既存手法との差分
- NVFP4/MXFP4 向け PTQ は現状 `code 最適 → scale 更新 → code 更新` のヒューリスティックが主流 → CHALICE は 1 つの quadratic objective で統一。
- Global multiplier の解析解 + incremental verifier により、候補数を増やしても計算コストが線形スケール。
- QuantForge と並ぶ 「MXFP4 PTQ を定式化で改善」系の論文。

## 注目度コメント
Hiroya focus **NVFP4 / MXFP4** に該当。[[items/2026-W50-013-paper-quantforge-mxfp4|QuantForge]] と同じ MXFP4/NVFP4 PTQ 最適化で、QuantForge は LLM program search、CHALICE は凸最適化に分解する対比的アプローチ。両方読んで「どちらが本番配布に向くか」を評価する価値あり。
