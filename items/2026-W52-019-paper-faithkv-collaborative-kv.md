---
id: "2026-W52-019"
type: paper
title: "FaithKV: Diagnosing and Mitigating Faithfulness Collapse in Heterogeneous KV-Cache Collaboration"
url: "https://arxiv.org/abs/2612.28330"
discovered: "2026-12-21"
published: "2026-12-17"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, mixed-precision]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

デバイス-エッジ協調 LLM 推論で、デバイス側 small LM が長く noisy なプライベート history の precomputed KV を edge LLM に共有する KV-only interface が personalized assistant の重要パラダイム化。この協調で precomputed cache の直接転送は edge 側の redundant prefill を回避、生テキストは on-device に残せる。しかし disjoint-donor counterfactual test と device-unique subset stratification で、既存の cross-model KV baseline は **faithfulness collapse** を起こすと指摘。FaithKV は診断手法と緩和策を提案。

## 手法

- **診断**: 複数デバイスの disjoint donor を使った counterfactual test で、edge LLM が device 固有情報を本当に反映しているか測定。
- **緩和**: cross-model KV 転送時に faithfulness-preserving projection を挿入、量子化 KV の場合は感度次元を higher precision で保持。

## 評価

- 対象モデル: device-side small LM + edge-side large LM collaboration
- ビット幅: KV は mixed precision (2-8 bit)
- 精度劣化: baseline (uniform KV transfer) 比で faithfulness metric を改善

## 既存手法との差分

- 既存: KV cache 直接転送 (uniform precision) で量的評価のみ。
- FaithKV: device 固有情報の faithfulness を counterfactual test で診断、mixed-precision 保護。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` の **"heterogeneous KV collaboration"** という新サブカテゴリ。W50 Faithfulness Is Not Free / W51 AuthorityKV / W52 AOD / W52 FaithKV と "KV 圧縮の壊れ方診断" 4 本連続着地のうち、唯一の **cross-model** KV の論文。device-edge の段階的推論 (W52 2612.27983 Contention-Aware On-Device と対) が focus tech の新境界。
