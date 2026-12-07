---
id: "2026-W50-010"
type: paper
title: "Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization"
url: "https://arxiv.org/abs/2612.01389"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Yun Ye, Zhaoqi Wu, Xueshu Wang, Cong Zhang]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: [QuaRot, SpinQuant]
tech: [rotation, outlier-handling, kv-cache-quant, calibration]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
LLM 量子化で広く使われる Hadamard 前処理(QuaRot / SpinQuant 等)の **「ランダム符号反転」をデータ分布に基づく貪欲選択に置き換える** training-free 手法 **GHA (Greedy Hadamard Alignment)** を提案。校正データから "pooled representative activation" を作り、flat target(peak を 1 箇所に残さない目標分布)を greedy search で選ぶ。符号パターンが決まった後の alignment step は解析的に最適。1 つの GHA preconditioner を複数レイヤ / モデル間で共有できる条件(activation が方向的に揃い、校正源間で安定)も分析。QuaRot / SpinQuant の randomized Hadamard baseline に対して post-quant 品質が向上、特に **KV cache quantization で最も大きな改善**。

## 手法
- **Pooled representative activation**:校正バッチをプーリングした 1 本の代表ベクトル。
- **Greedy sign search**:flat target(peak 最小化)を目標に、Hadamard ビットごとに符号を貪欲に選択。
- **Analytical alignment**:符号が決まった時点で alignment step は closed form で最適。
- **Transferability analysis**:1 つの preconditioner を使い回せる条件(方向整合 + 校正源間安定性)を実験で確認。
- Training 不要。

## 評価
- 対象モデル: 複数 LLM(abstract 内で詳細は明記されないが QuaRot/SpinQuant と直接比較する標準セットと予想)
- ビット幅: weight + activation + KV を含む包括的な PTQ 設定
- 精度劣化: Randomized Hadamard baseline(QuaRot / SpinQuant)より改善、**KV cache quantization で最大の gain**
- スループット: 推論時の変更なし(前処理のみ)

## 既存手法との差分
- QuaRot / SpinQuant の random sign は "分布を知らない前処理" である点を指摘。
- 校正データからの情報を Hadamard 前処理に注入する点が新しい。
- 複数レイヤ間で 1 つの preconditioner を共有できるため、デプロイ時のコストが低い。

## 注目度コメント
Hiroya focus(**kv-cache-quant** と rotation-based quant 全般)に該当。[[items/2026-W50-007-paper-sealkv|SealKV]] / [[items/2026-W50-009-paper-fast-4bit-kv-hopper|Fast 4-bit KV]] と並べると KV 量子化のレイヤ(fe-processing / 量子化方式 / kernel)が揃う。QuaRot/SpinQuant を使っている既存の vLLM/SGLang パイプラインに low-cost で入れ替え可能なため、実用性が高い。
