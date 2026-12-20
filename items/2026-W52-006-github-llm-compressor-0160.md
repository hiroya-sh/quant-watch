---
id: "2026-W52-006"
type: github
subtype: library
title: "vllm-project/llm-compressor: 0.16.0"
url: "https://github.com/vllm-project/llm-compressor/releases/tag/0.16.0"
discovered: "2026-12-21"
published: "2026-12-17"
repo: "vllm-project/llm-compressor"
release_tag: "0.16.0"
models: [Qwen/Qwen3.5, Qwen/Qwen3.6, zai-org/GLM-5.2, google/gemma-4]
architectures: [transformer, moe]
methods: [GPTQ, AWQ, AutoRound]
tech: [moe-quant, mixed-precision, weight-only, calibration, vllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約

llm-compressor 0.16.0 は **RAZOR / AIMER / HOPE の 3 種 MoE expert pruning modifier**、**lazy MoE linearization による sequential pipeline**（Mixtral-8×7B で 182.9s→117.9s, -35.6%）、**LUT-B codebook quantization**、**imatrix 既定化 + token-masked calibration**、**MTP support 拡張 (Qwen3.5/3.8, GLM-MoE-DSA, Qwen4-MoE)**、**AWQ gemma4 dynamic mappings + GQA value-to-output smoothing** を同時投入。

## 量子化関連の変更点

- **新規対応手法/フォーマット**:
  - **Expert pruning** (#3421, #3437, #3483, #3493): `RazorPruningModifier` / `AIMERExpertPruner` / `HOPEPruningModifier` を共通 `ExpertPruningModifierBase` 上に追加。MoE モデルのパラメータ削減経路。
  - **LUT-B quantization** (#3672): codebook observer + DP single-scale fitting + coordinate-descent scale-32 fitting、experimental package 配下。
  - **Model-free PTQ** (#3543, #3528): `OverthinkPenalizer` converter 追加、MoE router layer を default で ignore。
- **既存手法の改善**:
  - **Sequential pipeline perf** (#3531, #3630): meta tensor で modifier setup → trace → subgraph ごとに real weight を materialize。`lazy_linearization=True` で MoE expert conversion を遅延、sequential RTN を 35.6% (Mixtral-8×7B)、33.7% (Gemma4-26B-A4B)、10.6% (Qwen3-30B-A3B) 短縮。
  - **Token-masked calibration** (#3365, #3562, #3607): GPTQ Hessian + REAP/MoNe saliency statistics を `use_loss_mask=True` でアシスタント応答トークンに制限。
  - **imatrix by default** (#3449, #3554, #3454): imatrix が calibration data あり時の default observer に昇格、tuning 再調整 + MSE/iMatrix 数値統一。
  - **AWQ 改善** (#3347, #3456): opt-in GQA value-to-output smoothing + Gemma4 dynamic mappings。
  - **Pipeline controls** (#3271, #3651): `sequential_targets_per_subgraph="auto"`、layerwise compression を default 化。
- **対応モデル拡張**:
  - **MTP support** (#3409, #3420, #3608): Qwen3.5 / 3.8、GLM-MoE-DSA、Qwen4-MoE。
  - focus model `google/gemma-4` の AWQ dynamic mapping (#3347) = llm-compressor 側で初の gemma-4 専用経路。

## 影響範囲

- **ユーザ視点の変化**: MoE 量子化前の **expert pruning (RAZOR/AIMER/HOPE)** で base model のパラメータを減らしてから量子化できる。sequential pipeline の高速化で巨大 MoE (Mixtral-8×7B, Gemma4-26B-A4B) の one-shot RTN が 30-35% 短縮。token-masked calibration で assistant 側のみを使った Hessian 構築が可能 (chat モデルの RLHF 相性向上)。imatrix 既定化で llama.cpp の GGUF 系 calibration と数値整合。
- **API/CLI 変更の有無**: `lazy_linearization=True`、`use_loss_mask=True`、`sequential_targets_per_subgraph="auto"` 新規。Avishek Goswami が core maintainer として参画。

## 注目度コメント

**強推し**。focus tech `moe-quant` が **expert pruning (RAZOR/AIMER/HOPE) + MoE-aware sequential pipeline + token-masked GPTQ Hessian + Qwen4-MoE MTP** の 4 軸で deep 強化。focus model `google/gemma-4` の AWQ dynamic mapping 対応で、gemma-4 を W52 engine 側 (llama.cpp + vLLM compressed-tensors) と calibration 側 (llm-compressor + imatrix) の双方で量子化できる経路が揃い、15 週続いた gemma-4 engine 側ゼロが完全解消する兆し。Hiroya の火曜定例の calibration pipeline 変更の目玉。
