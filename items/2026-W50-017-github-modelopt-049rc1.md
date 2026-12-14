---
id: "2026-W50-017"
type: github
subtype: library
title: "NVIDIA/Model-Optimizer: 0.49.0rc1"
url: "https://github.com/NVIDIA/Model-Optimizer/releases/tag/0.49.0rc1"
discovered: "2026-12-07"
published: "2026-12-01"
repo: "NVIDIA/TensorRT-Model-Optimizer"
release_tag: "0.49.0rc1"
models: []
architectures: [transformer]
methods: [NVFP4, MXFP4]
tech: [low-bit-fp4, low-bit-fp8, ptq, qat, trtllm-ready]
priority: normal
sources: [github]
status: new
related: [2026-W50-002]
---

## 日本語要約
NVIDIA の Model-Optimizer(旧 TensorRT-Model-Optimizer)の **0.49.0rc1 pre-release**。TRT-LLM v1.4.0rc5 と同時期に出た校正/量子化ツールチェインの繋ぎ。release body は pip install コマンドのみで、具体的 changelog は未公開(通常 0.49.0 正式リリース時に差分明記される)。

## 量子化関連の変更点
- 新規対応手法/フォーマット: rc1 のため未公開。過去の rc 系列推移より、0.49 系では TRT-LLM v1.4 系に合わせた NVFP4 + MXFP4 + MXFP8 の校正パス追加が見込まれる。
- 既存手法の改善: 未公開。
- 対応モデル拡張: 未公開(TRT-LLM rc5 側で Kimi K3.1 Pro / GLM-5.3-Flash / Qwen3.8-Flash-Next / Gemma4-E4B が同週追加のため、校正側も追随想定)。

## 影響範囲
- ユーザ視点の変化: pre-release で public ではまだ fetch 推奨されない。production 投入は 0.49.0 正式待ち。
- API/CLI 変更の有無: 本 rc1 body では未公開。

## 注目度コメント
TRT-LLM v1.4.0rc5 と対になる校正ツールであり、Hiroya focus(NVFP4 / MXFP4)の計算パスを supply 側で担保する。正式 0.49.0 リリース時に再評価。
