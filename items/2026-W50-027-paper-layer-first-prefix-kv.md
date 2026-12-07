---
id: "2026-W50-027"
type: paper
title: "Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix"
url: "https://arxiv.org/abs/2612.05370"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Ruozhuo Gan, Yuedong Xu]
venue: "arXiv (cs.DC)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, paged-attention]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
長文脈 serving で host-to-device KV 転送が TTFT bottleneck。従来の token-first layout(RDMA 向け)は "全層が届いてから推論開始" を強制する。**Layer-first prefix KV cache loading** は layer 単位で逐次ロードし、1 層届いた段階から decode を開始する設計を Huawei CloudMatrix 上で実装・評価。

## 手法
- **Layer-first layout**:per-layer に KV を packing、layer k が届いた時点で layer 0..k の attention が可能。
- **CloudMatrix 最適化**:400G NIC + NVLink トポロジに合わせた per-layer chunk 配置。

## 評価
- 対象モデル: 大規模 LLM(CloudMatrix 本番ノード)
- スループット: TTFT 削減、layer 数に対するスケール改善

## 既存手法との差分
- token-first bulk RDMA → layer-first streaming。
- NVIDIA 側の prefix cache + direct linker と相補的。

## 注目度コメント
Huawei エコシステム(昇騰 Ascend + CloudMatrix)の serving 側論文として参考。sglang の direct linker(Kimi-K3.1 DSA/MLA/DCP、#49355)とアプローチが近く、systems 系。
