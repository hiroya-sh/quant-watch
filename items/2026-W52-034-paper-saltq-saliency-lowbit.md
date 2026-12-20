---
id: "2026-W52-034"
type: paper
title: "SALTQ: Saliency-Allocated Low-Bit Trainability for Quantized LLM Fine-Tuning"
url: "https://arxiv.org/abs/2612.24385"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [qat, mixed-precision, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

4 bit 未満での fine-tuning は adapter や FP16 column を介さず、整数コードと per-group 量子化パラメータの uniform low-bit weight-only checkpoint を直接出すべき。SALTQ は saliency 軸で trainability を deploy 表現内部に割当。損失の 2 次解析により、rounding コストが最大の column = activation energy が最大の input column が fine-tuning update で出力変動最大と一致、量子化誤差補修と task 適応を同時に実施。

## 手法

- Hessian trace approximation で各 input column の saliency を測定。
- saliency 上位の column のみ fine-tuning 中に higher precision (in-register) で update、他は low-bit 固定。
- deploy 時は uniform low-bit weight checkpoint を出力、adapter / FP16 column を含まない。

## 評価

- 対象モデル: Llama / Qwen 系
- ビット幅: 3-4 bit weight-only
- 精度劣化: QLoRA / GPTQ+LoRA 比で improvement + deploy single-format

## 注目度コメント

QAT 系の実用化論文。llm-compressor 0.16.0 (W52-006) の AWQ 改善 と対で、PTQ / QAT の双方で calibration-aware fine-tuning が進む。
