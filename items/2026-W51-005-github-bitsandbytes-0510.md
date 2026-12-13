---
id: "2026-W51-005"
type: github
subtype: library
title: "bitsandbytes-foundation/bitsandbytes: 0.51.0"
url: "https://github.com/bitsandbytes-foundation/bitsandbytes/releases/tag/0.51.0"
discovered: "2026-12-14"
published: "2026-12-11"
repo: "bitsandbytes-foundation/bitsandbytes"
release_tag: "0.51.0"
models: []
architectures: []
methods: [bitsandbytes, NF4, LLM.int8]
tech: [weight-only, low-bit-4, low-bit-fp8]
priority: normal
sources: [github]
status: new
related: []
---

## 日本語要約
bitsandbytes 0.51.0 が CUDA 13.4/13.5 ビルドを追加し、AMD ROCm 側で **RDNA3/RDNA3.5/RDNA4 向けの WMMA (matrix core) kernel を fused 4-bit GEMM に搭載** — fused パスが dequantize+F.linear より速くなる閾値が従来 8 行から 384-512 行に拡大。LLM.int8() が AMD Instinct MI300X で hipBLASLt アルゴリズム キャッシュにより大幅高速化。blockwise quantize/dequantize が 2^31 要素以上のテンソルに対応(CUDA/ROCm/CPU)。PyTorch 最小要件が 2.6 に、Linux aarch64 の CUDA 11.8/12.4 ビルドは停止(breaking)。

## 量子化関連の変更点
- 新規対応手法/フォーマット: AMD RDNA3/3.5/4 で WMMA 4-bit GEMM fused kernel (#2145)
- 既存手法の改善:
  - LLM.int8() を Instinct (MI300X 等) で高速化(hipBLASLt algo cache, #2100)
  - CUDA 側の LLM.int8() が non-contiguous input を正しく扱う (#2131)
  - 4-bit dequantize の AVX-512 CPU での誤計算を修正 (#2096)
  - QuantState の `nested_offset` を元 dtype で復元(prequant 重みロード時の drift 修正、#2147)
  - Blockwise (de)quantize が 2^31 要素以上のテンソル対応 (#2185)
- 対応モデル拡張: 直接のモデル追加はなし(汎用ライブラリ)

## 影響範囲
- ユーザ視点の変化: RDNA3/4 (Radeon 系) GPU で 4-bit GEMM が実用レンジ (~400 行) で加速、AMD Instinct MI300X の LLM.int8() サービングが従来の "初回呼び出しごとのアルゴ検索" ペナルティを排除。2^31 要素制限解除で 100B+ パラメータの blockwise 量子化が CPU/ROCm でも直接可能。
- API/CLI 変更の有無: PyTorch 最小 2.6 (BREAKING, #2171)、CUDA 12.1 Linux aarch64 ビルド停止(12.1 runtime は 12.4 build にフォールバック、#2170)。既存 API 変更なし。

## 注目度コメント
AMD GPU 側の量子化実用化が進んだ週 (vLLM v0.35.0 の ROCm MXFP4 MLA + bitsandbytes WMMA 4-bit + LLM.int8 MI300X 加速)。細かいバグ修正が多いが AMD 系配布モデルのユーザは upgrade メリット大。
