---
id: "2026-W50-020"
type: hf-model
title: "caveman-so/caveling-2-mini quant trio (GGUF + MLX-NVFP4 + MLX-8bit)"
url: "https://huggingface.co/caveman-so/caveling-2-mini-GGUF"
discovered: "2026-12-07"
published: "2026-12-01"
base_model: "caveling-2-mini"
models: []
architectures: [transformer]
methods: [NVFP4, GGUF]
tech: [low-bit-fp4, low-bit-4, low-bit-8, llamacpp-ready]
priority: normal
sources: [hf-models]
status: new
related: []
---

## 日本語要約
caveman-so/caveling-2-mini(ベース: caveling-2 系の mini)の量子化 3 本セット:**GGUF(DL 215,074 / Likes 187)**、MLX-NVFP4、MLX-8bit。NVFP4 を GGUF と MLX の 2 形式で配布した点が特徴。DL ベースでは Qwen4-35B-A3B wave に次ぐ水準で、caveling-2-mini は週内で最も伸びた小型モデル系の派生。

## 量子化仕様
- ベースモデル: caveling-2-mini
- 量子化手法: GGUF 標準の Q4_K_M / Q5_K_M 系 + MLX NVFP4 + MLX 8bit
- ビット幅: 4-bit (GGUF, MLX NVFP4) / 8-bit (MLX 8bit)
- 量子化対象: weight
- ファイルフォーマット: GGUF, MLX

## 精度報告(あれば)
- Model card ベースの精度報告は限定的だが、ggml-org NVFP4 pass-through(llama.cpp v1.1.1)との互換性を狙った配布構成。

## ダウンロード/利用状況
- GGUF 215k DL は小型モデル系の派生としては突出。Likes 187 で本週の HF モデル Likes 上位。
- MLX 2 系(NVFP4 + 8bit)が揃うため Apple Silicon 向け比較に便利。

## 注目度コメント
caveling-2-mini は独立系の小型モデルだが、NVFP4 を MLX で配布した点で [[items/2026-W50-004-github-llamacpp-b12857-b13030|llama.cpp b13030 Metal F8_E4M3]] の受け皿として注目。Hiroya focus **NVFP4** 周辺の実運用例。
