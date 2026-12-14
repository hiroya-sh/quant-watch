---
id: "2026-W49-042"
type: "github"
subtype: "library"
title: "ModelCloud/GPTQModel: v7.11.0 → v7.12.2-v2 (4 release bundle)"
url: "https://github.com/ModelCloud/GPTQModel/releases/tag/v7.12.2-v2"
discovered: "2026-11-30"
published: "2026-11-20"
repo: "ModelCloud/GPTQModel"
release_tag: "v7.11.0-v7.12.2-v2"
models: []
architectures: [transformer, moe, hybrid]
methods: [GPTQ, AWQ, NVFP4, EXL3]
tech: [weight-only, moe-quant, calibration, low-bit-fp4, mixed-precision]
priority: "normal"
sources: [github]
status: "new"
related: []
---

## 日本語要約

**本週 4 連発 (v7.11.0 / v7.11.2 / v7.11.4 / v7.12.2-v2)**。**v7.11.0** は **NF12 (12bit lossless)** 追加・**EXL3 distributed resumable**・OLMo Hybrid / Granite SWA/MoE SWA / Dots3 対応・Transformers 5.22 互換、NVFP4 の empty calibration 対応 (#3656/#3684/#3695)。**v7.11.2** は AWQ MoE experts の HF bridge 経由ロード (#4661/#4692)、calibration の padded/multimodal 対応。**v7.11.4** は AWQ MoE signature / balanced MoE device pool fold (#5095/#5104)。**v7.12.2-v2** は NVFP4 の underflow / histogram tail / all-zero block scale バグ修正 (#5652/#5651/#5696)、EORA の MoE padding 対応 (#5719)、calib の MoE grid mask (#5385)、MoE replica pinning 停止。

## 量子化関連の変更点

- NF12 lossless 12-bit 追加 (v7.11.0)
- EXL3 distributed resumable (v7.11.0)
- NVFP4 の多数バグ修正 (全 release で連続)
- AWQ MoE experts の HF bridge 経由 (v7.11.2)
- MoE calibration の padded/multimodal 対応 (v7.11.2)

## 影響範囲

- NVFP4 ckpt の品質再現性が向上 (underflow / histogram 修正)
- MoE calibration が padded batch で壊れていた既知バグが解消
