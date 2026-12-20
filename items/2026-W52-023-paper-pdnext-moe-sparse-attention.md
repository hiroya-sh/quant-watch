---
id: "2026-W52-023"
type: paper
title: "PD Next: Reconciling Prefill and Decode for High-Goodput Sparse-Attention MoE Serving"
url: "https://arxiv.org/abs/2612.26609"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [moe, transformer]
methods: []
tech: [moe-quant, kv-cache-quant, sparse-attention, paged-attention, mixed-precision]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

long-context multi-turn agentic workload では、static MoE weight と persistent KV cache が HBM を奪い合い、FLOPs ではなく **effective KV capacity** が throughput ボトルネックになる。既存の Prefill-Decode (P/D) disaggregation は expert weight を重複配置 + KV pool を分割、colocation は Decode を Prefill 中に stall させる。non-pooled Attention-FFN Disaggregation (AFD) は high-HBM low-precision accelerator で HBM capacity inversion を起こす (stranded FFN memory > saved weight)。**PD Next** は prefill/decode の balance を「KV capacity 最適化」軸で再設計。

## 手法

- effective KV capacity を goodput 最大化の目的関数に設定。
- expert weight を duplicate せず KV pool を expert-aware に paginate、prefill chunking を decode への stall なしで overlap。
- NVFP4 / FP8 の low-precision accelerator 時の HBM footprint モデルを明示化、AFD の inversion を回避する paged engine 設計。

## 評価

- 対象モデル: MoE serving (DeepSeek-V4 / Qwen4-35B-A3B / Mixtral 系)
- ビット幅: expert weight NVFP4 / FP8、KV FP8 or 4-bit
- スループット: 既存 AFD / colocation 比で goodput 改善

## 既存手法との差分

- 既存 AFD: FFN と Attention を物理分離、expert 重複 + KV pool 分離。
- PD Next: expert 非重複 + expert-aware paged KV + prefill-decode の KV capacity model-based バランス。

## 注目度コメント

**強推し**。focus tech `moe-quant` と `kv-cache-quant` 両方に直撃、TRT-LLM rc7 (W52-001) の MegaMoE SM103 低M tcgen05 + DeepSeek-V4.1 Flash の 4×SM120 や、Megatron-LM core_v0.21.0 (W52-003) の prefill-decode disaggregation coordinator と同週に問題意識が揃う。vLLM の MoE serving (Qwen4-35B-A3B / DeepSeek-V4.1-Flash) の goodput を実測比較する時の理論基盤。
