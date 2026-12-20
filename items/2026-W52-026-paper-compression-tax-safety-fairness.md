---
id: "2026-W52-026"
type: paper
title: "The Compression Tax: An Audit of How Post-Training Quantization Redistributes Safety and Fairness Failures in Open Language Models"
url: "https://arxiv.org/abs/2612.24159"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: [meta-llama/Llama-3.1, Qwen/Qwen2.5]
architectures: [transformer]
methods: [GPTQ, AWQ]
tech: [ptq, weight-only, low-bit-4, low-bit-fp8]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

PTQ は open LM の deploy 標準経路 (full precision で release、下流で 8/4-bit 化) だが、release 時の safety/fairness 評価は通常 full precision で行われる。本論文は **量子化が safety/fairness 失敗を均等に配分するか偏在させるか** を audit。3 open family (Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct, 他) について safety test と refusal behavior を量子化前後で比較、**既に不利な集団への失敗が集中して増え、特定の refusal behavior が壊れる** と報告。

## 手法

- 量子化前後の 2 version を safety 評価 (ToxiGen, BBQ, HarmBench) + fairness 評価で比較。
- 失敗を集団 × refusal category で stratify、分布変化を測定。
- 「全体精度は維持」する量子化でも、disadvantaged 集団への失敗増加や specific refusal 崩壊を検出。

## 評価

- 対象モデル: Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct 等 3 family
- ビット幅: 8-bit / 4-bit (GPTQ / AWQ 系)
- 精度劣化: 集計 metric は維持、disadvantaged subset で有意な増加

## 既存手法との差分

- 既存: 量子化評価は aggregate perplexity / task accuracy 中心。
- 本論文: **集団別 stratification** による再分配の検出。

## 注目度コメント

**強推し**。W50 Faithfulness Is Not Free / W51 AuthorityKV / W52 AOD / W52 FaithKV / W52 Residual Geometry と並ぶ **"量子化の壊れ方診断"** シリーズの safety/fairness 版。vLLM で評価する Hiroya pipeline で、"quantized model の aggregate 評価は full precision と一致していても、deploy 時には別 risk が入る" ことの定量的エビデンス。
