---
id: "2026-W50-009"
type: paper
title: "Fast 4-bit KV-Cache Decoding on Hopper GPUs Without FP4 Hardware"
url: "https://arxiv.org/abs/2611.30027"
discovered: "2026-12-07"
published: "2026-11-29"
authors: [Jian Zhang]
venue: "arXiv (cs.AR)"
models: []
architectures: [transformer]
methods: [NVFP4]
tech: [kv-cache-quant, low-bit-fp4, vllm-ready]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
**H100/H200(Hopper)には FP4 ハードウェアが無い**ため、vLLM の NVFP4 KV cache 用に FlashInfer が提供するカーネルは H200 で **メモリ帯域の 10-19%** しか使えておらず、FP8 KV cache より遅いという現実が広く知られている。本論文はこれが "format の限界" ではなく "実装の限界" であることを NVBit で命令カウントして実証:Hopper の発行予算(H200 で約 7 スレッド命令 / byte)に対し、現行 4-bit パスは 2-6 倍の命令を使い、かつ load/decode/matmul をシリアル化している。提案 decode kernel は **(a) TMA producer warp で load を分離、(b) register からテンサーコアに decode 値を直接流す cache layout、(c) 小さな query group 向けに swapped operands** を採用して予算内に収め、TRT-LLM の XQA と FlashAttention-4 の FP8 カーネルの速いほうと比べて **全 11 shape で 1.10-1.48× 高速**。

## 手法
- **NVBit による命令カウント**:発行予算のうち何%を kernel が消費しているかを ground truth として取得。
- **TMA producer warp**:load を専任 warp に分離し decode と overlap。
- **Register-fed TMA cache layout**:decode 値を shared memory を経由せず register から直接 tensor core に供給。
- **Swapped operands for small query groups**:MLA / GQA 系の少ない query head 数に対しては operand を入れ替え、テンサーコアの利用効率を上げる。
- H200 の発行予算 ~7 instr/byte を遵守する kernel 設計。

## 評価
- 対象モデル / 構成: 11 shape(abstract 内で詳細は明示されないが、typical GPT/LLaMA 系 head 配置と推定)
- ビット幅: 4-bit(NVFP4 → Hopper で FP4 HW なし → INT4 相当として処理)
- 精度劣化: 言及なし(デコード kernel の性能側論文)
- スループット: **全 11 shape で 1.10-1.48×** (TRT-LLM XQA + FlashAttention-4 FP8 の速い方を基準に)。Hopper 向け NVFP4 KV の実力値を初めて直接ベンチ。

## 既存手法との差分
- vLLM NVFP4 KV の実態(FlashInfer kernel 経由、H200 で帯域 10-19%)を定量的に批判し、format ではなく実装側の制約であることを示す。
- TRT-LLM XQA / FlashAttention-4 の FP8 と直接比較した初の NVFP4 KV decode kernel。
- 「FP4 hardware が無い世代でも NVFP4 の意味はある」と主張(NVFP4 が Blackwell 専用かのように誤解されがちな点を是正)。

## 注目度コメント
Hiroya focus **NVFP4 + kv-cache-quant + vllm-ready** 3 連ヒット。[[items/2026-W50-001-github-gptqmodel-v7140|GPTQModel v7.14.0]] の TurboQuant KV + [[items/2026-W50-003-github-sglang-v100|sglang v1.0.0]] の NVFP4 KV 改善と対で紹介すると、「NVFP4 KV の実運用側 bottleneck がどこか」が整理できる。H200 を持つ現場なら即試せる内容で、火曜定例の強推し候補。
