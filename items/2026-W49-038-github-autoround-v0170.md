---
id: "2026-W49-038"
type: "github"
subtype: "library"
title: "intel/auto-round: v0.17.0"
url: "https://github.com/intel/auto-round/releases/tag/v0.17.0"
discovered: "2026-11-30"
published: "2026-11-27"
repo: "intel/auto-round"
release_tag: "v0.17.0"
models: [moonshotai/Kimi-K2.7]
architectures: [transformer, moe]
methods: [AutoRound, NVFP4, MXFP4, SVDQuant]
tech: [weight-only, moe-quant, low-bit-fp4, mixed-precision]
priority: "high"
sources: [github]
status: "new"
related: []
---

## 日本語要約

**NVFP4_E5M3_GS (global scale) scheme 追加** (#2531)、**SVDQuant NVFP4 ckpt の vLLM-Omni 向け export** (#2445)、**LLMC/ModelOpt/Quark format NVFP4 → MXFP4 の相互変換** (#2492)、**W4A8 ARK XPU MoE kernel (int4 weight / int8 compute)** prefill+decode (#2143)、**Tensor Parallelism + LoRA + FP4 MoE tuning 速度最適化** (#2567)、**Kimi remote MoE の grad-aware inference** (#2496)。auto-round が NVFP4 の多形式 interop と MoE tuning の中心になりつつある。

## 量子化関連の変更点

- 新規対応手法: NVFP4_E5M3_GS、SVDQuant NVFP4 export、NVFP4↔MXFP4 変換、W4A8 ARK XPU MoE
- 既存手法の改善: TP + LoRA + FP4 MoE tuning 速度、Kimi remote MoE grad-aware inference (unified ...)
- 対応モデル拡張: Kimi (remote MoE)、vLLM-Omni 経由の SVDQuant NVFP4

## 影響範囲

- ユーザ視点の変化: NVFP4 ckpt を LLMC/ModelOpt/Quark の各 format で相互変換できる。FP4 MoE tuning が TP+LoRA 下で高速化
- 配布 ckpt: SVDQuant NVFP4 の vLLM-Omni 経由 export

## 注目度コメント

**強推し**。**focus = NVFP4 / moe-quant** 直撃。W36 の auto-round 0.15.0 以降の NVFP4 interop が本格化。HF の NVFP4 配布がさらに加速する基盤。
