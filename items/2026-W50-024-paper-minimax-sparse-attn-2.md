---
id: "2026-W50-024"
type: paper
title: "MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale"
url: "https://arxiv.org/abs/2612.07395"
discovered: "2026-12-07"
published: "2026-12-04"
authors: [Xunhao Lai, Vito Zhang, Yufeng Yang]
venue: "arXiv (cs.LG)"
models: [MiniMaxAI/MiniMax-M3]
architectures: [transformer, moe]
methods: []
tech: [sparse-attention, long-context-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
sparse attention は query あたり token 数を制限するが、理論 FLOPs 削減が必ずしも end-to-end 速度につながらない。現代 GPU では matrix-unit arithmetic intensity / 特殊関数ユニット throughput / 計算-通信-メモリの orchestration が本当の bottleneck。**MiniMax Sparse Attention 2 (MSA2)** はこれらの HW 制約と co-design された sparse attention を提案。Main Branch で shared-KV MQA を導入し、attention の情報再利用を強化しつつ、HW 使用率を最大化。

## 手法
- **Shared-KV MQA**(Main Branch):MQA(Multi-Query Attention)の KV を sparse branch 間で共有。
- **Hardware-aware orchestration**:tensor core の arithmetic intensity を保つように token 選択を設計、特殊関数(softmax 等)を分割して並列化。
- (詳細は本文)。

## 評価
- 対象モデル: MiniMax 系(abstract 内で詳細示唆、M3 系と推定)
- ビット幅: sparse attention の精度中心
- 精度劣化: dense attention 比
- スループット: HW 効率ベースで議論

## 既存手法との差分
- 理論 FLOPs のみ最適化する旧 sparse attn に対し、現代 GPU 制約を主軸に据えた。
- TRT-LLM v1.4.0rc5 の RocketKV / PrimTS / QSA sparse attention と並ぶ系譜。

## 注目度コメント
[[items/2026-W50-002-github-trtllm-v140rc5|TRT-LLM v1.4.0rc5]] の MiniMax-M3.1-Flash Rubin 対応と連動。sparse attention 側の論文で normal 枠。
