---
id: "2026-W52-005"
type: github
subtype: library
title: "vllm-project/compressed-tensors: 0.21.0"
url: "https://github.com/vllm-project/compressed-tensors/releases/tag/0.21.0"
discovered: "2026-12-21"
published: "2026-12-17"
repo: "vllm-project/compressed-tensors"
release_tag: "0.21.0"
models: []
architectures: [transformer, moe]
methods: [NVFP4, MXFP4, GPTQ, AWQ]
tech: [kv-cache-quant, moe-quant, low-bit-fp4, low-bit-fp8, mixed-precision, vllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約

compressed-tensors 0.21.0 は **ModelOpt / FP8 → compressed-tensors universal converter の公式サポート**、**LUT-B quantization (E8M0 tile scale)**、**MoE expert repacking (gate+up fuse)**、**exact target-regex consolidation** を追加、vLLM ネイティブに読み込める量子化モデルの供給経路を整備するリリース。LUT-B は block-32 scale で mean BF16 recovery を RTN 78.9%→84.6%、GPTQ 89.5%→93.6%、GPTQ+importance weighting 92.1%→95.2% に向上。

## 量子化関連の変更点

- **新規対応手法/フォーマット**:
  - **ModelOptConverter** (#1023): NVFP4 / W4A16_NVFP4 / FP8 / FP8_PER_CHANNEL_PER_TOKEN / FP8_PB_WO / INT8_SQ / W8A8_SQ_PER_CHANNEL / INT8_PB_WO / INT8_WO / MXFP8 / MIXED_PRECISION の ModelOpt checkpoint を compressed-tensors 形式に直接変換。`config.json` + `hf_quant_config.json` から config-driven 構築、mixed-precision merge、container module 解決、fnmatch ignore 翻訳、KV-cache scheme 引き継ぎ。
  - **FP8Converter** (#902): FP8 checkpoint を compressed-tensors に変換 (decompress/recompress なし)、quantized forward での calibration + 選択的 requantization が可能。
  - **LUT-B quantization** (#996): E8M0 tile scale + exact DP fitting、`one scale per tile` と `one scale per 32 elements in tile` の 2 layout (vLLM と layout 一致)。BF16 recovery 向上: RTN 78.9→84.6 / GPTQ 89.5→93.6 / GPTQ+importance 92.1→95.2。
  - **MoEExpertPacker** (#900, #1000): 2D per-expert MoE weight を 3D stacked expert tensor へ repack、量子化パラメータ併走、`gate_proj+up_proj` を `gate_up_proj` に optional fuse、ignore/target 書換、dependency-only shard skip。
- **既存手法の改善**:
  - **Exact target consolidation** (#1009): scheme target の module 名を checkpoint 名にマップ、anchored regex に折り畳み。numeric index rectangle を alternation に compact 化、class-name target は literal、ignore entry は concrete checkpoint 名維持。
  - **Layerwise + sequential pipelines**: `apply_quantization_config` / `apply_transform_config` / `match_named_modules` が `modules` 引数受理、`subgraph_offload_modules` が祖先の offloading kwargs を推論 (#930)。
  - **Leaner decompression** (#1071): `ModelCompressor.decompress_model` が `COMPRESSED` モジュールのみ decompress、unpacked + newly-added + already-decompressed layer は手を触れない。
  - **Meta-tensor onloading**: meta tensor の onload 挙動を定義、旧挙動削除。

## 影響範囲

- **ユーザ視点の変化**: NVIDIA ModelOpt で量子化した任意の NVFP4 / MXFP8 / FP8 checkpoint を **再量子化なしで vLLM load 形式に変換**できる。FP8 → compressed-tensors で量子化状態を保ったまま partial requant 可能、高速な iterative calibration。MoEExpertPacker で MoE 量子化の 2D→3D 再梱包が標準化、vLLM の MoE 推論に直結。
- **API/CLI 変更の有無**: `ModelOptNvfp4Converter` は backwards-compat subclass として残存。

## 注目度コメント

**強推し**。focus method `NVFP4` が vLLM 側の native 消費 (ground-truth) と完全互換、`MoE expert packing` が focus tech `moe-quant` に直撃、W52 llm-compressor 0.16.0 と対で vLLM native 量子化 pipeline を補強。NVIDIA Model-Optimizer (W51 0.48.1+0.49.0rc2+0.49.0) で出た任意の NVFP4/MXFP8 を vLLM で即ロードできる経路が確立 = **"Model-Optimizer → compressed-tensors → vLLM" が公式 pipeline**。
