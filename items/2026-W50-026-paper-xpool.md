---
id: "2026-W50-026"
type: paper
title: "XPool: A Zero-Redundancy, Near-Zero-Overhead Multi-Tier KV Pool for Sparse-Attention LLM Serving"
url: "https://arxiv.org/abs/2612.05921"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Donghua Jiang, Yuqing Yang, Yangjia Hu]
venue: "arXiv (cs.DC)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, sparse-attention, paged-attention]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
native sparse attention は per-step 計算と KV 読み出しを減らすが、**KV 全履歴は保持する**ため HBM が先に枯渇する。既存 offloader(GPU-as-Cache)は host DRAM をバックに置くが、現代 GPU HBM が host DRAM 容量に近づくと runtime KV 容量に転用できない。**XPool は zero-redundancy + near-zero-overhead の multi-tier KV pool**:GPU-cached と host DRAM の二重化を廃して、tier 間を "どちらに置くか" ではなく "合わせて K テナント枠として管理" する。

## 手法
- **Zero-redundancy**:GPU と host で同じ KV ページを持たず、テナント合計で容量算入。
- **Multi-tier pool**:GPU HBM / host DRAM / SSD の 3 層を透過的に管理、sparse attention の読み出しパターンに最適化。
- **Near-zero overhead**:ページ migration コストを隠蔽する async prefetch。

## 評価
- 対象モデル: native sparse attention モデル(DeepSeek 系等)
- ビット幅: lossless(圧縮ではなく tiering)
- スループット: sparse-attention の理想効率に近づける

## 既存手法との差分
- 既存の GPU-as-Cache は host DRAM 容量以上に伸びない。XPool は "GPU+host 合算" でテナント割当。

## 注目度コメント
sglang v1.0.0 の hicache + platform plugin KV dtype(#49717)の方向性と呼応する serving 側論文。Hiroya focus(kv-cache-quant)の周辺 kv-cache-compression-non-quant 系。
