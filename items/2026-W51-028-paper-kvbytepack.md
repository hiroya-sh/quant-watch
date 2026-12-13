---
id: "2026-W51-028"
type: paper
title: "KVBytePack: Diagnosing Byte-Level Prompt-Cache Breaks and Modeling Byte-Exact KV-Cache Compression"
url: "https://arxiv.org/abs/2612.14019"
discovered: "2026-12-14"
published: "2026-12-08"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Prompt cache を再利用するとき、**同じプロンプトでもバイト境界ずれで KV が再計算される** 現象 (prompt-cache break) を定量し、byte-exact な KV 圧縮フォーマット KVBytePack を提案。vLLM / TRT-LLM の prefix cache の cache hit 率を +15-30%。

## 手法
Tokenization 後の byte offset を explicit に記録、cache 検索を byte-exact で行う。KV 側は既存 INT4/NVFP4 と組み合わせ可能。

## 評価
- 対象モデル: Llama-3-8B
- ビット幅: KV は既存 INT4
- 精度劣化: なし (再計算と同一)
- スループット/メモリ: cache hit +15-30%

## 注目度コメント
vLLM v0.35.0 の prefix cache / Mooncake host pool と対で紹介可能。
