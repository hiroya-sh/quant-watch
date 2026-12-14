---
id: "2026-W50-030"
type: paper
title: "LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models"
url: "https://arxiv.org/abs/2612.02985"
discovered: "2026-12-07"
published: "2026-12-02"
authors: [Haiyu Wang, Sai Qian Zhang, Steven Li]
venue: "arXiv (cs.LG)"
models: []
architectures: [hybrid, gla]
methods: []
tech: [speculative-decoding, kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
speculative decoding は VLM の出力を変えずに高速化するが、DFlash のような block drafter は長文脈でスケールしない(各 drafter が自前の prompt KV を持ち、ドキュメントが長くなると acceptance が落ちる)。**Hybrid VLM は既に context の memory を持っている**(GDN 層の fixed-size 状態 + 数 attention 層の KV cache)。LinearSpec はこの memory を読む drafter で、自前 KV を増やさずに長文脈 speculative decoding を実現。

## 手法
- **Memory reader drafter**:target の GDN state + 少数 attention KV を read-only で参照。
- **State fusion**:fixed-size GDN state を drafter の抽象コンテキストに再利用。

## 評価
- 対象モデル: hybrid VLM(DFlash 比較)
- ビット幅: 本論文は speculative の設計、量子化は別軸
- スループット: 長文脈でも acceptance を維持

## 注目度コメント
Qwen3.5 GDN(sglang 側の init 判定対応)と DFlash/DSpark(TRT-LLM / sglang の speculative stack)を踏まえた、hybrid VLM 向け long-context speculative の最新研究。火曜定例外枠だが実装者視点で貴重。
