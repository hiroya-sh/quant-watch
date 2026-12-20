---
id: "2026-W52-018"
type: paper
title: "Beyond Static Fidelity: Append-Observational Distortion for KV Cache Compression"
url: "https://arxiv.org/abs/2612.27765"
discovered: "2026-12-21"
published: "2026-12-17"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-compression-non-quant, mixed-precision]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

KV cache 圧縮では「現在の attention 出力を保持する」ことと「将来の attention 行動を保持する」ことが別物。softmax attention では historical partition mass の差異が static な圧縮目的 (static fidelity) には見えず、新 token を append した時に顕在化する。本論文は **append-observational distortion (AOD)** という continuation-aware な compression framework を提案、separable attention kernel の表現限界を示し、量子化された attention state の compositional fidelity guarantee を導く。

## 手法

- 従来評価: 現時点の attention output 復元誤差 (static fidelity)。
- AOD: 新 token を append した時に生じる attention 出力変動を測定、"append された時に問題が出る" 失敗モードを定量化。
- separable attention kernel (softmax / linear attention 近似) で表現限界を理論的に導出。
- quantized KV state の long-sequence 下での fidelity 保証を compositional に (append 1 回ずつ) 証明。

## 評価

- 対象モデル: standard long-context LLM (本文参照)
- ビット幅: 2-4 bit KV
- 精度劣化: AOD を目的関数に取り込むと既存 "static fidelity" 比で long-generation 下の精度が改善 (abstract)

## 既存手法との差分

- 既存: KIVI / KVQuant / SealKV は「過去の attention 出力再現」を最適化。
- AOD: 「未来の attention 出力再現」=「continuation 下で崩れないか」を最適化。
- W50 Faithfulness Is Not Free / W51 AuthorityKV / W52 FaithKV と同系の "壊れ方診断" 側の理論論文。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` の **"評価尺度の再定義"** 論文。W50-W52 で KV 量子化が engine 側に多数到達する中、"どう評価すれば実用上安全か" の基準が揃っていなかった問題への答え。vLLM / TRT-LLM / Megatron-LM の NVFP4 KV / TurboQuant cold-page の long-run 安全性評価に直結。
