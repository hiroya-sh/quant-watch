---
id: "2026-W52-002"
type: github
subtype: library
title: "ModelCloud/GPTQModel: v7.15.0"
url: "https://github.com/ModelCloud/GPTQModel/releases/tag/v7.15.0"
discovered: "2026-12-21"
published: "2026-12-16"
repo: "ModelCloud/GPTQModel"
release_tag: "v7.15.0"
models: [Qwen/Qwen3.6, Qwen/Qwen3.5, deepseek-ai/DeepSeek-V4, moonshotai/Kimi-K2.7, MiniMaxAI/MiniMax-M3, meta-llama/Llama-3.3, google/gemma-3, mistralai/Mistral]
architectures: [transformer, moe]
methods: [GPTQ, TurboQuant, NVFP4, HQQ, AutoRound]
tech: [weight-only, kv-cache-quant, moe-quant, low-bit-2, low-bit-fp4, mixed-precision, llamacpp-ready, vllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約

GPTQModel v7.15.0 は **Standalone PyTorch (Transformers 非依存) の native 推論パス**、**Qwen4 dense/MoE (35B-A3B) と Molmo3 正式サポート**、**SealKV による 2/3/4-bit KV 量子化の fused CUDA + MLX cache**、**NF28/NF57 の lossless FP32/FP64 圧縮**、**LLVQ (2-bit Leech-lattice shape-gain)**、**FITQ/FTQ trellis format**、**native dense GGUF loader (12 architectures)**、**block-FP8 source (DeepSeek-V3/Kimi-K2/LongCat/A.X-K2) の 4-bit 量子化 no-dense-materialize**、**attention-sink per-token calibration policy** を同時投入する巨大リリース。

## 量子化関連の変更点

- **新規対応手法/フォーマット**:
  - **SealKV** (focus 隣接): `turboquant.md#sealkv` の keys と values を独立に 2/3/4-bit per coordinate で圧縮、fused CUDA replay + MLX cache (Apple Silicon)。GPTQModel の TurboQuant doc 配下に収納 = engine 側 TurboQuant 系列の新派生。
  - **LLVQ**: 2-bit Leech-lattice shape-gain quantization、CUDA + ROCm accelerated。NVIDIA GB10 で Llama 3.2 1B の balanced quantization が 42m07s → 9m30s、tensor identical。
  - **FITQ**: 2〜6 bit/weight の 7 rate trellis format、native CPU encoding、CPU/CUDA/ROCm/MLX packed inference。
  - **FTQ**: 1〜8 bit/weight trellis、Safetensors v1 projection interchange、GB10 kernel (encode/decode/prefill/grouped experts)。
  - **NF28/NF57**: FP32/FP64 の lossless 圧縮、nominal 28/57 bit/weight、CPU/CUDA/ROCm/MLX/Metal。
  - **Native dense GGUF loader**: Llama / Mistral / Gemma 3 / Qwen3 を含む 12 architectures。
  - **FP8 block-scale decode**: DeepSeek V3/Kimi K2/LongCat Flash/A.X-K2 を dense に materialize せず直接 4-bit 量子化。
- **既存手法の改善**:
  - Continuous batching + paged KV prefix sharing の native decoder サポート。
  - `CalibrationConfig.attention_sink` に per-token policy (`SinkTokenPolicy(exclude=True)` / `SinkTokenPolicy(weight=...)`)。
  - in-place activation-order permutation + embedding-table copy 削減で calibration peak memory 減、bit-identical 保証。
  - Apple Silicon Metal packed inference for LLVQ, Tetra, CPTC, NVFP4, SINQ, TWLA, VPTQ, EXL3 Q4NX/R4NX, Tenstorrent block-float。
- **対応モデル拡張**:
  - Qwen4 dense/MoE (35B-A3B 含む) + Molmo3 (Transformers 5.26+ 必須)
  - `EngramConfig` で Qwen4 MoE の tagged n-gram embedding table を分離量子化。
  - Standalone PyTorch: DeepSeek V4.1 / Kimi Linear / LongCat Flash / MiMo V2/V2.5 / MiniMax M3。

## 影響範囲

- **ユーザ視点の変化**: Transformers 無しで GPTQ を回せる Standalone モード、Qwen4-35B-A3B の公式 GPTQ 経路、SealKV で KV 2-bit まで、FITQ/FTQ で trellis 系低ビット (1-6bit) まで、NF28/NF57 で FP64 LLM(科学計算) の lossless 対応。llama.cpp の GGUF 資産を直接 load してさらに GPTQ 量子化できる lossless pipeline が確立。
- **API/CLI 変更の有無**: Transformers 5.26.0 以上必須 (integrated package)。`EngramConfig`、`CalibrationConfig.attention_sink`、`SinkTokenPolicy` 新規。

## 注目度コメント

**最強推し**。W50 の v7.14.0 (TurboQuant runtime softmax-attn KV + SINQ/TWLA/Tetra/OSTQuant/CPTC/MoEQuant 10+ 新手法) に続く W52 v7.15.0 で、GPTQModel が **量子化手法の試験台兼エコシステム統合基盤** 位置を確立。focus method `NVFP4` は Apple Silicon Metal まで拡大、focus method `TurboQuant` は SealKV として KV 量子化側面でも増殖、focus tech `moe-quant` は Qwen4 MoE / EngramConfig で深化。「GGUF loader + block-FP8 decode」で GPTQModel が llama.cpp エコシステムの PTQ ハブに。
