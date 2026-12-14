---
id: "2026-W50-048"
type: paper
title: "Compressing Gated DeltaNet States with a Shared Value Basis and an Adaptive Residual"
url: "https://arxiv.org/abs/2612.02307"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Ivan Krivorotov, Egor Maximov, Aleksei Merkelov]
venue: "arXiv (cs.LG)"
models: [Qwen/Qwen3.5]
architectures: [gla]
methods: []
tech: [kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Gated DeltaNet(GDN)は active request ごとに recurrent state matrix を持つ。本論文は **固定の重みで、層と request 間で共有する value basis を校正** + 生成中に適応する low-rank residual で、状態を圧縮。各 write は最大 1 つの new direction を導入、read は residual を含む更新済み factor から行い、その後 residual を spectral truncation(Spectral)または 1 plane rotation(Plane)で縮小。Qwen3.5-2B で **batch あたり persistent recurrent storage が 11.4% 削減**。

## 手法
- **Shared value basis**:層/request 共有の校正済み basis。
- **Adaptive low-rank residual**:生成中に伸縮。
- **Spectral / Plane reduction**:residual 縮小の 2 方式。

## 評価
- 対象モデル: Qwen3.5-2B
- 削減率: 11.4% persistent storage

## 注目度コメント
GDN state 圧縮の novel approach。Qwen3.5 GDN は TRT-LLM / sglang が標準サポート化しており、本論文は "state 量子化の次のステップ" になる可能性。
