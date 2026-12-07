---
id: "2026-W50-014"
type: paper
title: "A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier"
url: "https://arxiv.org/abs/2612.04985"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Haotian Gao, Feng Zhang, Changya Li, Guanghua Yu]
venue: "arXiv (cs.LG, survey)"
models: []
architectures: [transformer, moe]
methods: []
tech: []
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
2026 年版の LLM 量子化サーベイ。**Representation / Optimization / System** の 3 視点に加えて Evaluation / Application / Frontier まで含む設計思考のフレームワーク。Representation は「何を量子化するか・どう tensor を変換・分割・エンコードするか」、Optimization は「量子化後の精度最大化手法(PTQ / QAT / 混合精度)」、System は「ハードウェア + スケジューラとの統合」。Evaluation は「どのタスクで精度を測るか・HW 効率をどう測るか」、Application は「on-device / edge / serving の各ドメイン」、Frontier は「MoE 量子化 / KV cache 量子化 / FP4 系 / rotation-based など最新研究」をカバー。全体を貫く「target hardware と workload に対する quality / resource efficiency のバランス」というフレーミングが Hiroya の監視方針と直結。

## 手法
- サーベイ論文。独自手法なし。
- 分類フレームワーク:
  - Representation: weight / activation / KV、tensor 変換(rotation / Hadamard)、分割(per-channel / per-token / block-wise)、エンコード(INT / FP / NF / 微小スケール形式)。
  - Optimization: PTQ(GPTQ / AWQ / SmoothQuant / RTN)、QAT、mixed-precision、rotation、outlier-handling。
  - System: HW サポート(Blackwell FP4、Rubin MXFP6/8、Hopper FP8)、serving スタック(vLLM/sglang/TRT-LLM)、校正パイプライン。
- Evaluation: perplexity、downstream accuracy、efficient-inference metrics(throughput, TTFT, KV footprint)。
- Application: 推論(serving / edge)、学習(FP8 training、QAT)。
- Frontier: MoE 量子化、KV cache 量子化、FP4 / FP6 / FP8 と microscaling fmt、rotation-based 全般、diffusion-LLM への量子化。

## 評価
- Review 対象: 2024-2026 の主要手法と engine 実装を網羅。
- 範囲: 設計空間を 3 軸 × 3 視点で整理、評価軸を実務向けに揃える。

## 既存手法との差分
- 2024 年の既存量子化サーベイ群に比べ、**microscaling fmt(NVFP4/MXFP4/MXFP6)** / **KV cache 量子化**(KVQuant / SealKV / TurboQuant)/ **MoE 量子化**(EBSS/AGQ)/ **engine 側ネイティブ実装**(vLLM FP8 KV, sglang NVFP4 KV)まで含めた最新性がウリ。
- "representation / optimization / system" を明示的に切り分けたフレームは reader にとって地図として便利。

## 注目度コメント
Hiroya focus(NVFP4 / TurboQuant / PolarQuant / kv-cache-quant / moe-quant)を網羅するサーベイとして、火曜定例の背景資料に最適。新メンバー onboarding の読み物候補。Frontier 章で TurboQuant / PolarQuant / QJL の位置付けを確認したい。
