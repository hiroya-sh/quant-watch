---
id: "2026-W51-004"
type: github
subtype: library
title: "NVIDIA/Model-Optimizer: 0.48.1 + 0.49.0 (集約)"
url: "https://github.com/NVIDIA/Model-Optimizer/releases/tag/0.49.0"
discovered: "2026-12-14"
published: "2026-12-09"
repo: "NVIDIA/Model-Optimizer"
release_tag: "0.48.1, 0.49.0rc2, 0.49.0"
models: [Qwen/Qwen3.5, Qwen/Qwen3.6]
architectures: [moe, transformer]
methods: [AWQ, GPTQ, AutoRound, NVFP4]
tech: [kv-cache-quant, moe-quant, calibration, low-bit-2, mixed-precision]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約
NVIDIA/Model-Optimizer が W51 窓内に **0.48.1 → 0.49.0rc2 → 0.49.0** を立て続けに公開。目玉は **FSDP2 KV-cache AutoQuantize**(weight-then-KV の composed search、resumable per-rank checkpoint 対応、`examples/hf_ptq`)。もう一つは **GGML 量子化経路の llama.cpp 寄せ**: imatrix calibration (`algorithm: {method: imatrix}`) を llama.cpp と同じ sqrt(E[x²]) 重み付けで搭載、IQ1/IQ2 built-in recipe が imatrix を使うようになり、MoE experts にも expert ごとの imatrix statistic を適用。さらに **local_hessian が GGML IQ format のローカルスケール選択に拡張** (`perc_damp` default 0.3)、**GPTQ も HF fused MoE experts を expert ごとの Hessian で量子化**(従来はスキップ)。AutoQuantize が GGML formats の GPTQ + imatrix 候補を受理し、`format_shard` で並列計算 + `merge_auto_quantize_checkpoints` で結合、`finalize_algorithm` で search と layerwise algorithm (sequential GPTQ) を分離実行可能。

## 量子化関連の変更点
- 新規対応手法/フォーマット:
  - **FSDP2 KV-cache AutoQuantize** (data-parallel search、weight→KV composed、per-rank resumable)
  - **imatrix calibration for GGML** (llama.cpp の sqrt(E[x²]) 重み付け) 搭載。`iq1_s_experts_only` / `iq1_m_experts_only` recipe を追加(routed MoE experts のみ imatrix)
  - **local_hessian for GGML IQ formats** (`perc_damp` default 0.3) — IQ2_XXS/IQ2_XS で特に効果大
  - **GPTQ for HF fused MoE experts** (expert ごとの Hessian、従来 skipped)
  - AutoQuantize が GGML formats の `[{gptq}, {imatrix}]` / `[{gptq}, {local_hessian}]` 候補を受理
  - `format_shard=(index, count)` + `merge_auto_quantize_checkpoints` で検索を並列化
  - `auto_quantize.finalize_algorithm` で search と layerwise quant を分離(sequential GPTQ など)
- 既存手法の改善:
  - ONNX AWQ Lite/Full: `awqlite_reuse_activations` (opt-in、同じ input を持つ隣接 weight の calibration activation を共有)
  - ONNX AutoCast: `--calibrate_per_node` で node-by-node calibration(peak memory 削減)
  - `awq_lite`/`awq_full` に `use_weight_scale=False` 追加(activation-only AWQ scale search)
  - FSDP2 weight AutoQuantize で text-only Qwen conditional-generation checkpoints + linear-attention fusion group 保存
- 対応モデル拡張:
  - Qwen conditional-generation checkpoints (text-only) の FSDP2 KV AutoQuantize

## 影響範囲
- ユーザ視点の変化: **Model-Optimizer が GGML 量子化の主軸経路として llama.cpp の imatrix と等価の sqrt(E[x²]) 重み付けを採用** → PTQ → GGUF 配布の NVIDIA 側パイプラインが llama.cpp エコシステムと互換。**GPTQ が MoE experts にも効くようになった**ことで Qwen4-35B-A3B / DeepSeek-V4 クラスの MoE を expert 粒度で量子化可能。FSDP2 KV-cache AutoQuantize は大規模モデルの multi-node 量子化 workflow の決定版。
- API/CLI 変更の有無: ONNX extra が Linux x86-64 で ONNX Runtime 1.30.x + CUDA 13 を既定選択(要 CUDA 13 runtime + driver)。Transformers `>=5.5,<5.19` 要件(Windows ONNX LLM example)。

## 注目度コメント
GGML 量子化の NVIDIA 公式経路化 (imatrix + local_hessian) + MoE experts GPTQ + FSDP2 KV AutoQuantize は W51 を "engine + 量子化ライブラリ両輪リリース" 週たらしめる重要アップデート。火曜定例で W50 GPTQModel v7.14.0 (本週 PR 未マージ) と対で紹介すると、実装系の収束が見える。
