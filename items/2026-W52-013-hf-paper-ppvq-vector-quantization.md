---
id: "2026-W52-013"
type: hf-paper
title: "Pull-Push Vector Quantization: Learning Every Code without Auxiliary Losses"
url: "https://huggingface.co/papers/2612.21769"
arxiv_url: "https://arxiv.org/abs/2612.21769"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
hf_upvotes: 43
models: []
architectures: [transformer]
methods: []
tech: [calibration]
priority: normal
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約

自己回帰 (AR) 画像生成器は vector-quantized (VQ) tokenizer で画像を離散 token 列に表現するが、nearest-code 選択が codebook に gradient を渡さないため、codebook/commitment 損失という補助損失を必要としている。本論文は codebook loss gradient が reconstruction gradient とほぼ揃わず、commitment loss gradient は多くの encoder feature で reconstruction gradient と反対向きになる、と指摘。解決策として **Pull-Push Vector Quantization (PPVQ)** を提案、encoder feature との距離を Gaussian kernel で weighting して reconstruction gradient を全 code に伝搬、「選べば損失が下がる code は pull、そうでなければ push」の pull-push gradient で補助損失を置き換える。

## 手法

- VQ-VAE/VQ-GAN の codebook 学習において nearest-code 選択の gradient-less 問題を、距離カーネル経由で全 code へ gradient を分配することで解決。
- Gaussian kernel の幅がカリキュラム役を果たし、学習序盤で全 code が緩やかに引っ張られ、後半で rigid な nearest-code 境界に収束。
- 補助損失 (codebook/commitment) 完全撤廃、hyperparameter 数削減。

## 評価

- 対象モデル: AR image generator (VQ-VAE / VQ-GAN 系 tokenizer)
- ビット幅: 離散 code (通常 8-13 bit codebook)
- 精度劣化: PPVQ は reconstruction を改善 (具体数値は abstract 外)

## HF Papersでの注目度

- **upvote 数: 43** (本週 HF Papers 量子化系で最上位)
- コメントの傾向: VQ-VAE の補助損失依存を取り除くシンプルな処方として注目。image generator 中心だが、LLM 側 RQ-VAE (DSCS, arxiv 2612.27569) と対の議論。

## 注目度コメント

LLM 直接 focus ではないが、**VQ 学習の auxiliary loss 問題** という古典課題への新処方として image-text-to-image 系の下支え。本週 arxiv 2612.27569 (DSCS: Residual-Quantized RQ-VAE for generative retrieval) と対で記録 = VQ/RQ-VAE 系の tokenizer 学習改善が 2 本同時着地。
