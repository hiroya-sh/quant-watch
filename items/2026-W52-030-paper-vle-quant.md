---
id: "2026-W52-030"
type: paper
title: "VLE-Quant: Accurate Quantization of Vision-Language Encoders via Diversity-Aware Calibration and Representation Preservation"
url: "https://arxiv.org/abs/2612.21345"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: [GPTQ, AWQ]
tech: [ptq, calibration, weight-only, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

Vision-Language Encoder (VLE, CLIP-like dual-encoder の画像側 ViT) は VLM で下流再利用されるため、量子化すれば deploy 効率と end-to-end VLM 圧縮に直結。既存の VLE 量子化は VLM 内部処理として扱われ LLM 向け heuristic の流用に留まる。VLE-Quant は **diversity-aware calibration** と **representation preservation** で ViT 専用に PTQ を設計。

## 手法

- 多様な image domain から calibration sample を構成 (image classification / OCR / VQA 対応データ混合)。
- VLE 出力 embedding 空間の representation geometry (同義画像の cluster, 対比対の距離) を保持する regularizer。
- GPTQ / AWQ の weight-only PTQ を VLE ViT に特化。

## 評価

- 対象モデル: CLIP / SigLIP / EVA-CLIP 系 VLE
- ビット幅: W4A16 / W8A16
- 精度劣化: 既存の LLM 流用 PTQ 比で ImageNet classification / zero-shot retrieval で改善

## 注目度コメント

focus 直接外だが、VLM 系の量子化は VLE + decoder LLM の 2 ステージ構造で、VLE 側が重要なボトルネック。llm-compressor 0.16.0 (W52-006) の AWQ GQA value-to-output smoothing と対で VLM 量子化の pipeline が進む。
