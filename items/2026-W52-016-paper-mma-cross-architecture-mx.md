---
id: "2026-W52-016"
type: paper
title: "Not All Dot Products Are Equal: The Hidden MMA Arithmetic Design Space Drives Cross-Architecture LLM Inference Gaps"
url: "https://arxiv.org/abs/2612.26952"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: [NVFP4, MXFP4, MXFP6]
tech: [microscaling-formats, mixed-precision, low-bit-fp4]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

**同じ LLM を同じ Microscaling (MX) FP 形式で量子化しても、NVIDIA Hopper (H100) と Blackwell (GB200) で推論結果が異なる**、という本質的問題を提示。cross-architecture emulation により、matrix-multiply-accumulate (MMA) の accumulation microarchitecture が唯一の差分と証明 (OCP MX 仕様は implementation-defined を残している)。Hopper と Blackwell で emulate した MMA 構成が物理 GPU 実行と bit-exact の log-probability を生成、decoder-only / encoder-only / MoE benchmark で全て再現される。

## 手法

- OCP Microscaling 仕様の "implementation-defined" な MMA accumulation 挙動を列挙。
- H100 と GB200 の MMA 挙動を reverse engineer、cross-architecture emulator を実装。
- Hopper で Blackwell MMA を emulate、Blackwell で Hopper MMA を emulate、それぞれ bit-exact log-prob を得ることで「accumulate 部分が唯一の違い」と証明。

## 評価

- 対象モデル: decoder-only / encoder-only / MoE の数系統 (名称は本文)
- ビット幅: MX FP (NVFP4 / MXFP4 / MXFP6)
- 精度劣化: 本論文は劣化評価ではなく、**再現性/決定性問題** の提示。

## 既存手法との差分

- 既存のアブレーションは「MX format の choice」や「bit width」を変数とするが、本論文は **同じ format・同じ bit width でも GPU 世代で結果が変わる** 点を示す。
- OCP 仕様が明示的に「implementation-defined」とした部分を活用した evaluation。

## 注目度コメント

**最強推し**。focus method `NVFP4` / `MXFP4` の **engine 側 reproducibility 問題** を正面から分析、W51 W52 で vLLM / TRT-LLM / Megatron-LM が NVFP4 を production 展開している最中にタイムリー。Hiroya が複数 GPU 世代で同じ量子化モデルの評価を比較する時、本論文の指摘が base となる。cross-architecture emulator が公開されれば regression test 基盤に。
