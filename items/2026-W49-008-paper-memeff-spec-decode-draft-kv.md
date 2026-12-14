---
id: "2026-W49-008"
type: "paper"
title: "Memory-Efficient Speculative Decoding with Quantized Draft KV Cache"
url: "https://arxiv.org/abs/2611.20565"
discovered: "2026-11-30"
published: "2026-11-16"
authors: [Saksham Gupta, Michael Li]
venue: "arXiv"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: []
tech: [kv-cache-quant, speculative-decoding, per-channel, per-token, low-bit-4]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

**speculative decoding の draft KV cache だけを K4V4 (per-channel key / per-token value) で量子化**。target cache と verifier は BF16 のまま保持し、target correction rule を変えずに **draft cache を 66.20% 削減 + 両 cache 合計 を 54.72% 削減**。6 model pair で検証。

## 手法

- target cache / verifier: BF16 で保持 (acceptance 不変)
- draft cache: K4V4 (per-channel key + per-token value)
- naive per-token では K8V4 が K4V8 を 10.87pp 上回るが、per-channel key を使うと差が消える
- Qwen 統制実験で **key 側量子化の選択だけで優劣逆転**を示す

## 評価

- 対象モデル: 6 (target, draft) pair
- ビット幅: K4V4 (per-channel K + per-token V)
- 結果: draft cache memory -66.20%、合計 -54.72%、acceptance ほぼ保持

## 既存手法との差分

W46 FP8 Draft KV (vLLM) が "draft dtype を target と揃える" 方向、本論文は **「draft だけを積極的に低 bit 化して target は触らない」**方向。vLLM 側で #65198 (Draft KV = target dtype) と対照的な設計。

## 注目度コメント

**focus = kv-cache-quant** + speculative decoding の組合せ。vLLM / TRT-LLM の spec decode (DSpark/DFlash) と直接比較できる抽象。W47 NarrowSpec (draft hidden width) と layering 可能。
