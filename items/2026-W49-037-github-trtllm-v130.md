---
id: "2026-W49-037"
type: "github"
subtype: "library"
title: "NVIDIA/TensorRT-LLM: v1.3.0"
url: "https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0"
discovered: "2026-11-30"
published: "2026-11-20"
repo: "NVIDIA/TensorRT-LLM"
release_tag: "v1.3.0"
models: [google/gemma-4, deepseek-ai/DeepSeek-V4, deepseek-ai/DeepSeek-V3, Qwen/Qwen3, Qwen/Qwen3.5, Qwen/Qwen3.6, MiniMaxAI/MiniMax-M3, moonshotai/Kimi-K2.7]
architectures: [transformer, moe]
methods: [NVFP4, MXFP4, MXFP8, FP8, AWQ, GPTQ]
tech: [kv-cache-quant, moe-quant, low-bit-fp4, low-bit-fp8, mixed-precision, trtllm-ready, cold-page-compression, tri-attention]
priority: "high"
sources: [github]
status: "new"
related: []
---

## 日本語要約

TRT-LLM の **stable メジャー**。**KV cache 圧縮に TriAttention と NVFP4 cold-page compression** を追加、**NVFP4 KV cache と disk cache** を導入 (focus 直撃)。**W4A16 NVFP4 weight-only via Marlin** で **NVFP4 ckpt が Hopper / Ada Lovelace でも走る**ようになり、vllm_runnable_ground_truth 相当の NVFP4 普及が TRT-LLM 側でも広がった。**tunable NVFP4 quantization** も追加。Gemma 4 は Blackwell 対応 (multimodal 含む)、Qwen3.5/3.6/3.8-Flash-Next 対応、**Router Replay (`return_routed_experts`)** で RL training 用の per-token routing 取得。MXFP8 (W8A8) linear + MoE 対応 (MiniMax-M3 のような MXFP8 ckpt が serve 可能)。

## 量子化関連の変更点

- 新規対応手法: TriAttention / NVFP4 cold-page compression (KV cache 圧縮)、NVFP4 KV cache + disk cache、W4A16 NVFP4 weight-only via Marlin (Hopper/Ada 展開)、tunable NVFP4、MXFP8 (W8A8) linear + MoE、`MEGAMOE_DEEPGEMM` / `MEGAMOE_CUTEDSL` / `CUTEDSL_FC12` (Rubin only) / `MARLIN` MoE backends
- 既存手法の改善: locality domain (uGPU) localization for NVFP4 MoE on Rubin (既定 on、`DISABLE_LOCALITY_DOMAINS=1` で解除)、`trtllm-serve --kv_cache_dtype`、Router Replay for RL
- 対応モデル拡張: Gemma 4 (Blackwell multimodal)、Qwen3.5/3.6/3.8-Flash-Next (Blackwell NVFP4)、DeepSeek-V4 (NVFP4 cold-page, NoPE/RoPE 2FP4 split)、Kimi K3 kernel fusion
- Breaking: AutoDeploy / Star Attention / WIDEEP MoE backend 削除。TRITON MoE backend は 3 ヶ月後廃止。KV cache transfer timeout の既定が 60s に

## 影響範囲

- ユーザ視点の変化: Hopper でも NVFP4 ckpt を W4A16 Marlin で走らせられる (focus NVFP4 の H100 利用拡大)。NVFP4 cold-page は opt-in、DeepSeek-V4 の NoPE/RoPE split (`nvfp4_residual_dim=64`) に注意。`skip_rope_quantization=True` で元精度維持可能
- API 変更: Breaking change 多数 (上記)。Known issue: Kimi K3 NVFP4 tokenizer / GLM-5.2 NVFP4 GB200 TP=8 segfault / EAGLE3 Qwen3-235B NVFP4

## 注目度コメント

**最強推し**。**NVFP4 KV + cold-page compression + TriAttention + Hopper W4A16 Marlin** は focus=kv-cache-quant/NVFP4/moe-quant に完全一致。Blackwell / Hopper / Rubin の 3 世代を同一 release で跨ぐ。TurboQuant / PolarQuant / QJL は本 release body に出現せず。
