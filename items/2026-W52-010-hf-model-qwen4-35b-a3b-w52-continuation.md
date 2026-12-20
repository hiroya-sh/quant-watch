---
id: "2026-W52-010"
type: hf-model
title: "Qwen4-35B-A3B W52 continuation wave (78 variants, 30.3k DL)"
url: "https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-GGUF"
discovered: "2026-12-21"
published: "2026-12-14"
base_model: "Qwen/Qwen4-35B-A3B"
models: [Qwen/Qwen3.6]
architectures: [transformer, moe]
methods: [GPTQ, NVFP4, MXFP4, GGUF, EXL3]
tech: [weight-only, kv-cache-quant, moe-quant, low-bit-fp4, low-bit-fp8, low-bit-2, mixed-precision, llamacpp-ready]
priority: high
sources: [hf-models]
status: new
related: []
---

## 日本語要約

Qwen4-35B-A3B の量子化 wave が W50 の初爆発 (795 派生)、W51 の継続 (1 aggregate) に続き **W52 で 78 派生、合計 DL 30,311** と継続。本週の特徴は **(1) uncensored/abliterated 系 "Chiseled Strata" (WarCollarIndustries, DL 9,933)**、**(2) RTX40 専用 NVFP4 "Basalt" variants (FahadAlAlawi 3,305 他)**、**(3) MLX 2bit-P50 (changliu8541)**、**(4) HessianMX8 (kataguru)**、**(5) NGRAM (LoSboccacc)** のような **calibration/architecture-aware 系 format**、**(6) 新規 trusted org mradermacher が Chiseled-GGUF で DL 3,347** を占める点。engine 側 TRT-LLM v1.4.0rc7 の Qwen4-35B-A3B RTX PRO 6000 recipe と llama.cpp b13391/b13522 の Vulkan IQ2_S/NVFP4 +10-38% と同週同期。

## 量子化仕様

- **ベースモデル**: Qwen/Qwen4-35B-A3B (W50 初登場、MoE、35B 総 - 3B activated)。
- **量子化手法 (代表例)**:
  - **WarCollarIndustries/Qwen4-35B-A3B-Chiseled-Strata** (DL 9,933): "Chiseled Strata" = 段階的 bit allocation + abliterated
  - **mradermacher/Qwen4-35B-A3B-Chiseled-GGUF** (DL 3,347, trusted): Chiseled 系 GGUF
  - **FahadAlAlawi/Qwen4-35B-A3B-Unbound-Basalt-RTX40** (DL 3,305): NVFP4 RTX40 series 専用
  - **disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt** (DL 2,259): MXFP8 + PLE + Q8_0 KV 混合
  - **kennuardo/Qwen4-35B-A3B-Uncensored-NVIDIA-NVFP4-Strata-GGUF** (DL 1,750)
  - **AIconjured/Qwen4-35b-HauhauCS-Balanced-NVFP4** (DL 1,537)
  - **LuckyStep/Swift-Qwen4-35B-A3B-KF4-DenseINT8-QEngine** (DL 453): KF4 + Dense INT8 の QEngine 形式
  - **changliu8541/Qwen4-35B-A3B-MLX-2bit-P50** (DL 264): MLX 2bit P50 (percentile 50 ベース bit alloc)
  - **kataguru/Qwen4-35B-A3B-HessianMX8-Basalt** (DL 164): Hessian + MXFP8 校正
  - **halt95/Qwen4-35B-A3B-abliterated-W4A16-Merlin** (DL 115): W4A16 compressed-tensors Merlin layout
  - **loetmacht/Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE** (DL 212, LK 2): PLE Q8 + NVFP4 (本 wave の PLE 系代表)
  - **omkardamame/Qwen4-35B-A3B-DFlash2-v3** (DL 180): Qwen4-A3B の DFlash2 (TRT-LLM の DSpark 前身)
- **ビット幅**: 2bit (MLX P50) 〜 Q8 (PLE); NVFP4/MXFP4/MXFP8 の 4-8bit 系が最多
- **量子化対象**: weight + MoE expert gate/up + PLE (per-layer embedding) + KV mix
- **ファイルフォーマット**: GGUF, MLX, EXL3, safetensors (NVFP4/MXFP4), Merlin layout (vLLM)

## 精度報告

派生側 benchmark 公開はほぼなし。engine 側 benchmark:
- llama.cpp b13391 (Vulkan): Qwen4-35B-A3B IQ2_S pp512 444→619 t/s (**+38.8%**)
- llama.cpp b13522: NVFP4 系 Qwen3.5/3.6/3.8-A3B で +10-16% decode
- TRT-LLM rc7: RTX PRO 6000 recipe (reasoning controls + automatic parser) 公開

## ダウンロード/利用状況

- 78 派生 / 30.3k DL は W50 の 795 派生 / 3.7M DL より小さいが、1 日あたり派生速度は依然高水準。
- **trusted org**: mradermacher (Chiseled-GGUF DL 3,347) + WarCollarIndustries (Chiseled-Strata DL 9,933) が wave の代表。
- **新フォーマット集結**: HessianMX8 (Hessian + MXFP8 校正)、KF4+DenseINT8 (QEngine)、NGRAM (LoSboccacc)、Merlin W4A16 (vLLM)、MLX P50 2bit。

## 注目度コメント

**強推し**。focus method `NVFP4` + `MXFP4` が最多、focus tech `moe-quant` + `kv-cache-quant` 深耕、engine 側 TRT-LLM rc7 + llama.cpp b13522 の Qwen4-35B-A3B 専用パス完成と同期。W50→W51→W52 の 3 週連続で Qwen4-35B-A3B が **"frontier MoE を量子化実験の試験台にする標準モデル"** 地位を確立。
