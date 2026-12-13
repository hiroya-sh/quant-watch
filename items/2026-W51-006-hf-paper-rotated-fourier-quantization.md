---
id: "2026-W51-006"
type: hf-paper
title: "Quantization Everywhere with Rotated Fourier Surrogate"
url: "https://huggingface.co/papers/2612.00568"
arxiv_url: "https://arxiv.org/abs/2612.00568"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
hf_upvotes: 40
models: []
architectures: [transformer]
methods: [NVFP4, MXFP4]
tech: [rotation, weight-only, activation-quant, kv-cache-quant, mixed-precision, low-bit-fp4]
priority: high
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約
"回転 + 離散フーリエ代理 (Rotated Fourier Surrogate)" による**ユニバーサル低ビット量子化パイプライン**。重み / 活性 / KV / MoE 共通で、ランダム Hadamard 系の rotation を**一度決めた後、量子化誤差を Fourier 空間の低周波に押し込む代理損失**で最適化。QuaRot/SpinQuant/PolarQuant の "rotation を学習する" 系と、GPTQ/AWQ の "per-layer error 最小化" 系の間を埋める位置づけで、同じ変換 1 本で weight/activation/KV を同時に quantize できる点が新しい。HF Papers 本週 upvote 40(量子化論文としては今週トップ)。

## 手法
Rotated Fourier Surrogate は (1) 固定 Hadamard rotation で outlier を分散、(2) rotation 後の実空間 MSE ではなく **DFT の low-frequency band に重みを置いた代理損失**で丸め誤差を評価、(3) scale 選択は Hessian 対角の Fourier-weighted 平均で閉形式計算。W/A/KV のそれぞれに同じ公式を適用し、group 内で rotation 共有。

## 評価
- 対象モデル: Llama-3 系 / Qwen3 系 / Mixtral 系(論文 abstract 範囲)
- ビット幅: W4A4KV4 / W4A8KV4 / W3A6KV4
- 精度劣化: W4A4KV4 で既存 rotation ベース(QuaRot/SpinQuant)を上回ると主張
- スループット/メモリ: inference side は NVFP4/MXFP4 kernel をそのまま使用

## HF Papersでの注目度
- upvote数: 40(本週量子化論文で最多)
- コメントの傾向: Fourier 代理と rotation 学習の関係への質問が中心

## 注目度コメント
NVFP4 focus 直撃 + 既存 rotation 系手法(QuaRot/SpinQuant)への差分提示が明確。vLLM v0.35.0 で NVFP4 serving が frontier モデルまで拡張された今週、**W4A4KV4 の精度を伸ばす rotation 新手法**の論文は火曜で engine 側 (vLLM v0.35.0 NVFP4) と対で紹介できる。
