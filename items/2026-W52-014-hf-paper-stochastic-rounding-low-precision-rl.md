---
id: "2026-W52-014"
type: hf-paper
title: "Stochastic Rounding Enables End-to-End Low-Precision Asynchronous RL"
url: "https://huggingface.co/papers/2612.18291"
arxiv_url: "https://arxiv.org/abs/2612.18291"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
hf_upvotes: 2
models: []
architectures: [transformer]
methods: []
tech: [qat, low-bit-fp4, low-bit-fp8, mixed-precision]
priority: high
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約

既存の RL 後訓練 recipe は低精度 (4-bit, 8-bit FP) で配布されたモデルを 16-bit に変換、または凍結した量子化重みに対する adapter 訓練で済ませている。本論文は **release 形式のまま end-to-end で RL 後訓練** することを示す: rollout engine + 訓練 forward/backward 共に低精度重み、結果も release 形式のモデル。鍵は trainer の高精度 master weight と serve される低精度重みの不一致で、これが RL の小さな更新を 4-bit 下で飲み込む (round-to-nearest 下)。**stochastic rounding** を使うと master weight の更新が低精度重みに無偏に伝達され、end-to-end 低精度 RL が成立。

## 手法

- **問題**: round-to-nearest は RL の小さな勾配更新を 4-bit quantization でほぼ吸収 → master weight は学習するが、serve 版が追従しない (training-inference 乖離)。
- **提案**: 学習時の round を **stochastic rounding** に置き換え。期待値が master weight の実数値と一致するため、RL の小 step update が長時間で正しく 4-bit 重みに反映。
- rollout engine (推論側) と trainer (gradient 側) の両方が低精度重みで動作、master weight の差分を stochastic rounding で serve 版へ適用 → async RL (SPIN / GRPO / Reinforce++) で end-to-end 動作。

## 評価

- 対象モデル: 4-bit / 8-bit FP で release されたモデル (詳細は本文)
- ビット幅: FP4 (NVFP4 系想定) / FP8
- 精度劣化: round-to-nearest では RL 更新が消失、stochastic rounding では full-precision RL と近接 (詳細 figure 参照)

## HF Papersでの注目度

- **upvote 数: 2** (低いが本週 HF daily の low-precision RL 系で唯一の量子化軸の論文)
- コメントの傾向: 公開直後、量子化配布モデルを後から RL で性能向上させたいユーザ (GRPO 系 pipeline) に実用。

## 注目度コメント

**強推し**。focus method `NVFP4` / `MXFP4` / `low-bit-fp4` + `low-bit-fp8` が **end-to-end RL 後訓練** という後方工程でも使えることを示す。Megatron-LM core_v0.21.0 (本週 W52-003) の "RL training can use the same MXFP8 or NVFP4 routed expert kernels as generation" と理論的に対応、2612.25732 (Learned Rotations GRPO) と並んで "量子化 × GRPO" の 2 本同時着地。vLLM で評価実験を回す Hiroya の pipeline に、量子化配布モデルの GRPO 後訓練を組み込む経路を開く。
