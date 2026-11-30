---
id: "2026-W49-005"
type: "paper"
title: "VR-SparseQuant: Accurate FP4 Quantization with 2:4 Sparsity on Vera Rubin"
url: "https://arxiv.org/abs/2611.25717"
discovered: "2026-11-30"
published: "2026-11-19"
authors: [Samir Khaki, Wei-Chen Wang, Song Han, Ryan Hanrui Wang]
venue: "arXiv"
models: [nvidia/Nemotron]
architectures: [transformer]
methods: [NVFP4, MXFP4]
tech: [activation-quant, low-bit-fp4, mixed-precision, sparse-attention]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

Vera Rubin (SM120 想定) の新 FP4 (**UE5M3 direct block scaling**, 本論文で **VRFP4** と呼称) 上で、**elementwise 2:4 sparsity を使って活性化 FP4 の精度を取り戻す**手法。sparse な 2 stream を重ねて FP4 budget を超えずに大誤差活性化を精密化。Nemotron-3-Nano などで 4-bit activation の品質劣化を回復。

## 手法

- Vera Rubin の elementwise 2:4 sparsity: 同じ FP4 budget 内で 2 本の sparse stream を重畳
- 大誤差を持つ activation を sparse refinement stream で補正
- offline scale-ratio calibration で runtime search 不要
- shared-weight GEMM で 2 stream を効率的に accumulate

## 評価

- 対象モデル: Nemotron-3-Nano ほか
- ビット幅: W_FP4 × A_FP4 + 2:4 refinement
- 精度劣化: dense FP4 を大きく改善
- HW: Vera Rubin (VRFP4 format)

## 既存手法との差分

MXFP4/NVFP4 は Blackwell native、本論文は **次世代 Rubin の VRFP4 format 第一の論文群の 1 つ**。TRT-LLM v1.3.0 の "Qwen3.5 Rubin preview" と Rubin 時代の活性化量子化の正答を占める。

## 注目度コメント

**focus = NVFP4** 近傍で、しかも **次世代 GPU 時代の FP4 品質問題**に対する最初期の解。W47 SoScale (block-scale) と layering できる。火曜定例の方向性枠。
