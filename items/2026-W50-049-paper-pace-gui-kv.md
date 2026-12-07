---
id: "2026-W50-049"
type: paper
title: "PACE: Predicting Action-Critical Evidence for KV Cache Compression in GUI Agents"
url: "https://arxiv.org/abs/2612.07418"
discovered: "2026-12-07"
published: "2026-12-04"
authors: [Haoxiang Lei, Weikai Xu, Yuhang Zhan]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, vla-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
GUI エージェント(VLM 駆動で mobile/desktop/web を操作)は高解像度スクリーンショットを使うため **長大 multimodal interaction history** が KV cache を圧迫し、action latency + prediction accuracy を悪化させる。既存 KV 圧縮は prefill attention / 表現で entry を選ぶが、**action 予測に必要な情報を正確に反映しない**。PACE は **action-critical evidence を予測** する圧縮ポリシーで、GUI エージェント特化の KV 選択を提案。

## 手法
- **Action-critical evidence prediction**:次 action に必要な過去 token を分類器で予測。
- **GUI-specific selection**:スクリーンショット位置情報を活用。

## 評価
- 対象: GUI agent benchmark
- 精度: action accuracy 改善 + KV 削減

## 注目度コメント
VLA(Vision-Language-Action)系の KV 圧縮。GPT-5 を含む agent 推論の実運用で頭打ちになる領域。
