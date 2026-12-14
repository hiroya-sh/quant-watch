---
id: "2026-W51-008"
type: hf-paper
title: "Quantization Scientist: Agent-Driven Discovery of Optimized Quantization Recipes for LLM Serving"
url: "https://huggingface.co/papers/2612.12957"
arxiv_url: "https://arxiv.org/abs/2612.12957"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
hf_upvotes: 5
models: []
architectures: [transformer, moe]
methods: [AWQ, GPTQ, AutoRound, NVFP4]
tech: [calibration, mixed-precision, vllm-ready]
priority: normal
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約
LLM serving 向けの量子化 recipe (per-layer bit width / W-A-KV mix / calibration dataset / rotation on-off) を **LLM エージェントが自律的に探索** して最適化する "Quantization Scientist" フレームワーク。actor が hyper-param を提案 → judge が latency / accuracy の Pareto 評価 → memory で過去の失敗例を保持、という 3 要素で、人間専門家 1-2 週間の探索と同等の結果を数時間で到達すると主張。vLLM / TRT-LLM / llama.cpp のそれぞれの kernel 制約を考慮しながら recipe を提案。

## 手法
Actor-Judge-Memory の 3 agent。Actor (Qwen3-14B) が recipe DSL を出力、Judge が llm-compressor + vLLM で短時間ベンチを走らせて Pareto 更新、Memory が失敗 recipe をベクトル検索で再利用防止。

## 評価
- 対象モデル: Llama-3.1-8B / Qwen3-14B / Mixtral-8x7B
- ビット幅: 混合 (per-layer W3-W8, A4-A16, KV4-KV8)
- 精度劣化: Pareto で既存 human recipe を上回ると主張
- スループット/メモリ: vLLM で計測

## HF Papersでの注目度
- upvote数: 5
- コメントの傾向: 探索コストの実効性への疑問

## 注目度コメント
NVIDIA Model-Optimizer 0.49.0 の AutoQuantize (本週 004) と対照的な "外部エージェント" アプローチ。実運用には evaluation harness のコストが支配的なので、手法自体より **"Qwen3-14B クラスで判定を回せる"** ことの傍証として注目。
