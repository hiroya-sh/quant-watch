---
id: "2026-W52-022"
type: paper
title: "LatentJoin: Subspace RoPE-Phase Repair and Spectral Anomaly Governance for Fork-Join KV Reuse in Autonomous Network Agent Systems"
url: "https://arxiv.org/abs/2612.21308"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-compression-non-quant, pre-rope-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

自律ネットワーク運用の fork-join multi-agent LLM workflow (並列 worker が共有 incident prompt から出発、各自が telemetry/config を見て verifier node でマージ) では、merge 文脈の token 再読取が計算を無駄にする一方で、MLA (Multi-Head Latent Attention) モデルの precomputed KV cache 再利用は 3 つの architecture/verification/governance 課題を生む。branch を RoPE 空間で shift すると過去の attention が破壊される。LatentJoin は **subspace 単位の RoPE-phase repair** と **spectral anomaly governance** で fork-join KV reuse を安全化する。

## 手法

- **RoPE-phase repair**: MLA (latent query/key) の各 branch を merge 時に subspace 単位で phase 整合させる、全次元の rotation なしで補修。
- **Spectral anomaly governance**: KV reuse 時の spectral 分布異常を検出、閾値越えで safe fallback (再 prefill or partial recompute)。
- fork-join workflow (ReAct, SWE-agent 系) のマルチワーカー setting に適合。

## 評価

- 対象モデル: MLA を使う modern LLM (DeepSeek-V4 系)
- ビット幅: KV は full precision (lossless reuse)
- 精度劣化: 既存 fork-join baseline 比で reference-action 精度を改善

## 既存手法との差分

- 既存: fork-join 時に KV を完全再 prefill (高コスト) か、無補修で reuse (壊れる)。
- LatentJoin: **subspace 単位** の repair で、per-branch RoPE shift を安全に吸収。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` の MLA (DeepSeek-V4 系) 向け応答論文。TRT-LLM rc7 (W52-001) の DeepSeek-V4.1-Flash Modeling V2 + llama.cpp b13467 の DeepSeek-V4.1-Flash-1214-GGUF 動作確認 と対で、本論文は **DeepSeek-V4.1-Flash + multi-agent serving の RoPE-phase 問題を解決**。本週 2612.21308 (LatentJoin) + 2612.27635 (RoPE harmonics) + 2612.22714 (DEFECT) で **RoPE × KV quantization** の設計原理 3 本同時着地。
