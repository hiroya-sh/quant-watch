---
id: "2026-W51-002"
type: github
subtype: library
title: "NVIDIA/TensorRT-LLM: v1.4.0rc6"
url: "https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc6"
discovered: "2026-12-14"
published: "2026-12-09"
repo: "NVIDIA/TensorRT-LLM"
release_tag: "v1.4.0rc6"
models: [mistralai/Mistral, deepseek-ai/DeepSeek-V4, Qwen/Qwen3.8, moonshotai/Kimi-K2.7]
architectures: [moe, transformer]
methods: [TurboQuant, NVFP4, MXFP4]
tech: [kv-cache-quant, moe-quant, low-bit-fp4, low-bit-fp8, trtllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約
TRT-LLM v1.4.0rc6 が **TurboQuant をプロトタイプの cold-page KV cache 圧縮フォーマット (host と disk tier 向け、#22095) として初実装**。NVIDIA 公式配布に TurboQuant が入ったのは前週 GPTQModel v7.14.0 の runtime softmax-attn KV 実装に続き2本目で、engine 側でも定着の兆し。Modeling V2 ターゲットに Mistral Large 4 NVFP4 (GB300/VR200)、DeepSeek-V4.1-Flash NVFP4 (GB300 disaggregated)、Qwen3.8-27B-NVFP4 (RTX PRO 6000 Blackwell SM120 単一 GPU)、Beam NVFP4 (4x GB300) を追加。Inkling 2 Small 公式サポートも入り、NGC PyTorch 26.11 (CUDA 13.5 / PyTorch 2.15) に移行。

## 量子化関連の変更点
- 新規対応手法/フォーマット:
  - **TurboQuant: prototype cold-page KV cache compression format for host and disk tiers (#22095)** ⭐ (Hiroya focus 直撃、engine 公式としては 2本目)
  - FP4 MLA context-KV expansion (strided SM100 path) の chunked prefill 対応 (#23360)
  - VisualGen layer と denoising-step quantization exclusions (出力品質保護, #22120)
  - Warp-level FP8 per-token quantization tactic for VisualGen + cache-miss fallback 修正 (#22652)
  - Wan 2.2 attention を FP8 + static-FP8 block operations on Rubin (#20836)
- 既存手法の改善:
  - Native KV cache manager V2 sleep/wake without V1 fallback (BREAKING, #21221)
  - Serving: KV cache manager V2 crash fix for chunked prefill overflow (既知バグとして記録)
  - DSpark confidence scheduling for Kimi K3 (DeepSeek-V4 path 再利用, #22400)
  - KV block reuse under aggregated Helix (Kimi K3 KDA recurrent state 含む, #22577)
  - One-model MTP + Eagle3 を KV connector 付き context server で許可 (#22415)
- 対応モデル拡張:
  - Mistral Large 4 NVFP4 on GB300/VR200 (with DSpark drafting #21693, #23408)
  - DeepSeek-V4.1-Flash NVFP4 on GB300 (disaggregated context+generation, #22792)
  - Qwen3.8-27B-NVFP4 on single RTX PRO 6000 Blackwell (SM120, #22204)
  - Beam NVFP4 on 4x GB300 via LLM() and trtllm-serve (#21473)
  - Inkling 2 checkpoints + Inkling reasoning/tool parsers (#22625, #22626)
  - MiniMax-H3 / FastH3 (DeCo-Attention) Modeling V2 専用化 (#23013)

## 影響範囲
- ユーザ視点の変化: NVFP4 が Modeling V2 で Mistral Large 4 / DeepSeek-V4.1-Flash / Qwen3.8-27B / Beam まで広がり、**frontier モデルの NVFP4 serving が GB300/VR200/SM120 の全 SKU で揃った**。TurboQuant cold-page KV は論文側 (2605系) からの engine 統合リードタイム半年でプロトタイプながら公式デモ到達。
- API/CLI 変更の有無: NGC PyTorch 26.11 image (CUDA 13.5 / PyTorch 2.15) 必須、Python 3.12 (BREAKING, #22642)。Responses API の parallel_tool_calls を既定で true に変更(OpenAI 互換、BREAKING, #21153)。GPU memory-report API が rank 別構造化レコードを返す(BREAKING, #22840)。DoRA adapter を LoRA として silent 実行していたのを拒絶に変更(#22737)。

## 注目度コメント
**TurboQuant が NVIDIA 公式 engine にプロトタイプ到達** (Hiroya focus 直撃)。W50 GPTQModel v7.14.0 の runtime softmax-attn KV に続く 2 本目で、engine 側 TurboQuant 定着の兆候が明確。NVFP4 Modeling V2 の frontier 展開と合わせて、火曜定例の engine 強推し候補。
