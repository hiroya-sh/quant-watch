---
id: "2026-W50-015"
type: paper
title: "Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error"
url: "https://arxiv.org/abs/2612.03029"
discovered: "2026-12-07"
published: "2026-12-02"
authors: [Shrey Shah, Rohith Kukkala]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, low-bit-4, outlier-handling, rotation, per-channel]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
4-bit local KV cache 量子化がモデルによっては品質を保ち、他方では大きく崩れる現象を分析し、原因を **"永続的な channel offset が共有 range を食い潰している"** 点に特定。固定 offset は exact softmax attention では相殺されるが、**rounding によって position-varying error に変貌し、相対 logits を変える**。8 モデルの実測で、value penalty は小さいが key sensitivity が大きく変わり、rare rounding-code change が時間方向の誤差エネルギーの多くを占める。2 つの bias 付きアーキテクチャでは、**rotated key-projection bias が 1 層目の key エネルギーのほぼ全てを占める** → 量子化前に差分を引き、後で戻すだけで "激しい 4-bit 劣化" を修復可能。StableLM は固定 mean を引くだけでなく positional trajectory を追跡するとさらに改善。

## 手法
- **Shared range diagnosis**:per-channel の shared range を食い潰す offset を可視化し、rounding 誤差に化ける量を測定。
- **Native-key 測定**:rounding-code change の時間方向エネルギーを定量化。
- **Bias subtract-restore repair**:rotated key-projection bias を量子化前に subtract し、量子化後に restore するだけで修復。
- **StableLM 向けの拡張**:positional trajectory を追跡し、offset が時間とともに動く場合も対応。

## 評価
- 対象モデル: 8 モデル(abstract 内で具体名は Partial、StableLM 言及あり)
- ビット幅: 4-bit local KV
- 精度劣化: 既存 local KV で "severe degradation" を示すモデル群で、subtract-restore 後に修復
- スループット/メモリ: 推論側不変、校正時に offset 計算のみ追加

## 既存手法との差分
- KVQuant / NVFP4 KV / SealKV と異なり、"なぜ崩れるか" を offset × rounding で説明した診断論文。
- 既存は "低ビット化で崩れたら rotation / per-head scaling で対処" が標準だったが、この論文は per-channel offset を明示的に扱う。
- [[items/2026-W50-010-paper-hadamard-alignment|GHA (Greedy Hadamard Alignment)]] と相補的:GHA は rotation 側、Local Affine は offset 側で治す。

## 注目度コメント
Hiroya focus **kv-cache-quant** に直撃、かつ "なぜ特定モデルで 4-bit KV が崩れるか" に対する clear な answer を提供。火曜定例で [[items/2026-W50-007-paper-sealkv|SealKV]] / [[items/2026-W50-009-paper-fast-4bit-kv-hopper|Fast 4-bit KV]] / [[items/2026-W50-010-paper-hadamard-alignment|GHA]] / [[items/2026-W50-015-paper-local-affine-kv|Local Affine KV]] の 4 本で「4-bit KV 量子化の実運用化」ブロックを構成できる。
