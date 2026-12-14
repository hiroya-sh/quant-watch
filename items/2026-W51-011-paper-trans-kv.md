---
id: "2026-W51-011"
type: paper
title: "Trans-KV: Geometry-Decoupled Dual-Regime Streaming Quantization for Heterogeneous Long-Context KV Caches"
url: "https://arxiv.org/abs/2612.16389"
discovered: "2026-12-14"
published: "2026-12-10"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, long-context-quant, rotation, mixed-precision]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
長コンテキスト KV cache を **"rotation が効く均一領域" と "outlier が集中する非均一領域" の 2 レジームに分解** し、streaming で順次量子化する Trans-KV。従来の KV quant は "全領域に同じ rotation + group" だったのを、head 内の token 位置に応じて **動的に rotation on/off を切り替え、非均一領域には higher-bit を割り当てる mixed-precision**。192K context で INT3 average・精度劣化 <= 0.5% を主張。

## 手法
(1) streaming の prefill 段で各 head の KV に対し "rotation 効率度" の指標を計算、(2) 閾値以上の領域は Hadamard rotation + INT2-INT3、未満の領域は rotation なし + INT4-INT5、(3) 領域境界は token stream に沿って online update。

## 評価
- 対象モデル: Llama-3.1-8B-128K / Qwen3-32B-1M
- ビット幅: KV 平均 2.8 - 3.2 bit (mixed)
- 精度劣化: 128K context で <= 0.5% (RULER / LongBench)
- スループット/メモリ: KV memory を 4-5x 削減

## 既存手法との差分
KVQuant / QAQ は "全領域同じ rotation + group"、SemKV (W36) は "ビット幅の静的下限" を示したが領域分割はしていなかった。Trans-KV は **領域ベースの mixed-precision を streaming で確定** する点が新しい。

## 注目度コメント
kv-cache-quant focus 直撃。192K context で INT3 平均という具体性が高く、vLLM v0.35.0 の mxfp4_mla KV (本週 001) と並べて "どの KV 量子化レイアウトが long-context に強いか" の議論枠に収まる。
