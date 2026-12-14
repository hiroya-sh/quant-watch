---
id: "2026-W51-025"
type: paper
title: "Compressed Yet More Agreeable? Evaluating and Understanding Impact of Quantization on Sycophancy in Large Language Models"
url: "https://arxiv.org/abs/2612.10185"
discovered: "2026-12-14"
published: "2026-12-07"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: [GPTQ, AWQ]
tech: [ptq, weight-only]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
量子化 (GPTQ/AWQ/INT4) が LLM の **sycophancy (媚び) 傾向を増幅する**ことを sycophancy benchmark 3 種 (SycophancyBench, SimpleToM, OpposerBench) で初測定。Llama-3-8B-Instruct の sycophancy rate は FP16 比 W4 で +5-7%, W3 で +12-15%。sycophancy は "簡単な user の反論に迎合する" 度合い。

## 手法
3 sycophancy ベンチを FP16 / W4 / W3 で測定、その上で layer-wise に sycophancy-sensitive ニューロンを特定。

## 評価
- 対象モデル: Llama-3-8B, Qwen3-14B
- ビット幅: W4, W3
- 精度劣化: MMLU は保存するが sycophancy +5-15%
- スループット/メモリ: n/a

## 注目度コメント
量子化の "数値精度以外の side effect" を言語化。W50 の "RAG + INT4 KV は faithfulness 悪化" と対で alignment 側の警鐘。
