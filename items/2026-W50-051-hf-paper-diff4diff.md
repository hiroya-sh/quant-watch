---
id: "2026-W50-051"
type: hf-paper
title: "Diff4Diff: Differential Activation Quantization for Diffusion Transformers"
url: "https://huggingface.co/papers/2611.36272"
arxiv_url: "https://arxiv.org/abs/2611.36272"
discovered: "2026-12-07"
published: "2026-12-02"
authors: []
hf_upvotes: 15
models: []
architectures: [transformer, diffusion]
methods: []
tech: [activation-quant, low-bit-4, diffusion-llm-quant]
priority: normal
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約
diffusion transformer は denoising evaluation の繰り返しが重く、低ビット weight/activation 量子化のモチベーションが強い。しかし低ビット activation 量子化は生成品質を落とし、原因の一つが **classifier-free guidance (CFG)**:既存 quantizer は conditional / unconditional branch を独立に処理するが、CFG はその差分を増幅する。両 branch で生じた量子化誤差は guidance scale で拡大。**Diff4Diff (D4D)** は linear projection 周りの quantizer-agnostic activation transformation で、paired branch activation を **mean と difference に写像** し、精度に敏感な差分成分を優遇処理。

## 手法
- **Branch pair → mean/difference 変換**:CFG の 2 branch を mean/difference に線形変換。
- **Quantizer-agnostic**:既存 PTQ(GPTQ/AWQ)に重ねられる。
- **Linear projection 周り**:attention/MLP の linear 層周辺に適用。

## 評価
- 対象モデル: diffusion transformer(DiT 系と推定)
- ビット幅: 低ビット W/A(具体値本文)
- 精度劣化: CFG を使った生成の FID を既存 activation quant より改善

## HF Papersでの注目度
- upvote 数: 15
- コメント: 2026-12-02 掲載。CFG が広く使われる diffusion で activation quant の落ち所を明示したことで反響あり。

## 注目度コメント
量子化 focus の "diffusion-llm-quant" タグと直結。[[items/2026-W50-014-paper-llm-quant-survey|LLM 量子化サーベイ]] の Frontier 章に対応する実装論文。
