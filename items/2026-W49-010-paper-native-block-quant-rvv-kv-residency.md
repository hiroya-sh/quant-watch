---
id: "2026-W49-010"
type: "paper"
title: "Native Block-Quantized Matrix Multiplication and Explicit K/V Residency with Dual-View Access for LLM Inference on RISC-V Vector Processors"
url: "https://arxiv.org/abs/2611.31937"
discovered: "2026-11-30"
published: "2026-11-24"
authors: [Weiying Wang, Yuanyang Xiang, Zhiwei Zhang]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-4, kv-cache-quant, block-wise]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

RVV (RISC-V Vector) で LLM 推論を加速するために **Quantized Block Streams (QBS)** と **Attention/KV Context (AKV)** の 2 プリミティブを提案。block 量子化整数 MM と FP32 順序 accumulate を一体化し、K/V を local に常駐させる dual-view アクセスを追加。projection/MatMul で **35.68×, 51.34× (geomean)**、decode attention で **1.45× (vs tiled RVV)** 高速化。

## 手法

- QBS: native-block format 処理 + block 走査 + 整数計算 + 順序 FP32 accumulate を 1 execution
- AKV: K/V を local に常駐させ、計算方向に合わせた operand view を提供
- RTL cycle-accurate 評価

## 評価

- 対象: RVV ベクトル拡張の LLM 推論 (projection / matmul / decode attention)
- 比較: tiled RVV
- 結果: projection/matmul 35.68× / 51.34× geomean、decode attention 1.45×

## 注目度コメント

RVV プロセッサは量子化 LLM の実装ターゲットとして存在感がじわり増加。vLLM / llama.cpp の CPU パスの先にある ISA 拡張として押さえる。
