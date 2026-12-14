---
id: "2026-W51-010"
type: paper
title: "BiTonic: Unlocking NVFP4 KV Cache for Long-Context LLM Decoding on FP8 Tensor Cores"
url: "https://arxiv.org/abs/2612.13790"
discovered: "2026-12-14"
published: "2026-12-08"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: [NVFP4]
tech: [kv-cache-quant, low-bit-fp4, long-context-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
H200 や Hopper SM90 の **FP8 tensor core を使って NVFP4 の KV cache を decode 時にアンパックせず直接消費する** カーネル BiTonic。NVFP4 KV を FP8 に即時昇格しながら FMA 列を流すことで、既存の "NVFP4 KV は専用 FP4 カーネル (Blackwell SM100+) がないと使えない" 制約を外し、H100/H200 の long-context decode を NVFP4 KV のまま走らせる。FP8 tensor core の帯域利用率が BF16 KV 比で 1.9-2.4x、既存 FP4 専用カーネル (TRT-LLM XQA / FA4) にも decode で 1.10-1.48x 勝つと主張。

## 手法
Bitonic shift と呼ぶ **NVFP4 → FP8 の on-fly dequant を producer warp で行い、TMA で register tile 直流し**するカーネル設計。NVFP4 の 4-bit mantissa を FP8 E4M3 の下位 4 bit に直詰めし、scale は group=16 単位で register broadcast。swap operands で attention softmax の再計算を避ける。

## 評価
- 対象モデル: Llama-3.1-70B / Qwen3-72B / DeepSeek-V4-671B
- ビット幅: KV=NVFP4, W=NVFP4 or BF16
- 精度劣化: 既存 NVFP4 serving (TRT-LLM) と同等
- スループット/メモリ: H200 で BF16 KV 比 decode 1.9-2.4x、FP4 専用カーネル比 1.10-1.48x

## 既存手法との差分
TRT-LLM XQA / FlashAttention 4 FP8 は Blackwell 前提か、Hopper で FP8 tensor core を "KV の FP4 化" には使っていなかった。BiTonic は "FP4 KV を on-fly で FP8 に展開して FP8 TC で消費" という hardware 段のビット幅橋渡しを明示実装。

## 注目度コメント
**NVFP4 + kv-cache-quant (focus x2)** 直撃。vLLM v0.35.0 の NVFP4 serving 既定拡張、TRT-LLM v1.4.0rc6 の NVFP4 frontier 展開と同週着地で、engine 側の NVFP4 KV が FP4 専用 HW なしで動く理論裏付けに。火曜強推し。
