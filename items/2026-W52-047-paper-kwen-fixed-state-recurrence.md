---
id: "2026-W52-047"
type: paper
title: "Kwen: From Post-Trained Qwen to Fixed-State Recurrence"
url: "https://arxiv.org/abs/2612.28848"
discovered: "2026-12-21"
published: "2026-12-17"
authors: []
venue: "arxiv"
models: [Qwen/Qwen3.5]
architectures: [hybrid, linear-attention, mamba]
methods: []
tech: [latent-compaction]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

full attention は任意過去 token へのアクセスを可能にするが KV cache が context 長で増大。Kimi Delta Attention (KDA) は KV pair を fixed-size recurrent state に圧縮することで成長を回避するが、後続 update が earlier association を上書きして long-range retrieval を損なう場合がある。**Kwen** (KDA reborn in Qwen) は post-trained Qwen3.5 teacher から fully recurrent model を作る変換、teacher の Gated Delta Network (GDN) を通常 KDA に、full-attention layer を expanded-state 版に置換。

## 手法

- Qwen3.5 teacher の GDN layer → KDA layer、full-attention layer → expanded-state KDA layer に置換。
- 蒸留で association overwrite を軽減、long-range retrieval を保持。

## 評価

- 対象モデル: Qwen3.5 base
- metric: long-context retrieval accuracy, full attention vs Kwen

## 注目度コメント

focus `tech: kv-cache-quant` の **"KV を捨てる (recurrent 置換)"** 別軸。Megatron-LM core_v0.21.0 (W52-003) の KDA layer サポートと直結。
