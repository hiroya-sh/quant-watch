---
id: "2026-W49-006"
type: "paper"
title: "Fine-Tuning Gemma 4 Edge Models for MATLAB Signal-Processing Code with SFT and QLoRA on a Laptop iGPU"
url: "https://arxiv.org/abs/2611.23205"
discovered: "2026-11-30"
published: "2026-11-17"
authors: [Mehmet Altan Toksöz]
venue: "arXiv"
models: [google/gemma-4]
architectures: [transformer]
methods: [bitsandbytes]
tech: [low-bit-4, qat, weight-only]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

**Gemma 4 E2B / E4B を QLoRA + INT8 weight (OpenVINO deploy) で laptop iGPU 上で DSP MATLAB 生成タスクに適用**。E4B で合格率 32/66 → 47/66。アダプタが **符号規約・単位・配列 shape の systematic error をほぼ除去**するが、信号合成そのものは改善せず。

## 手法

- Gemma 4 edge: E2B / E4B の 2 サイズ
- 66 件の DSP MATLAB サブタスク × 11 category の SFT + LoRA / QLoRA
- 量子化 LoRA + INT8 weight (OpenVINO) で iGPU 推論

## 評価

- 対象モデル: Gemma 4 E2B / E4B
- SFT: pass rate 18/66 → 37/66 (E2B), 32/66 → 47/66 (E4B)
- 分類: 符号・単位・shape の convention error は直るが、信号合成・ノイズ生成は依然誤る

## 既存手法との差分

公式 Gemma 4 edge の QLoRA 事例は少なく、**laptop iGPU + OpenVINO で QLoRA を動かすレシピ**として参考価値あり。W46 ModelOpt 0.48.0 の `google/gemma-4-26B-A4B-it` NVFP4 alias とは別系統。

## 注目度コメント

**focus = google/gemma-4** の数少ない実機事例。iGPU + INT8 weight + QLoRA の実装 recipe として、Gemma 4 系の fine-tuning 検討に直接使える。
