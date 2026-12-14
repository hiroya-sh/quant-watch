---
id: "2026-W50-011"
type: paper
title: "Integer-Exact Microscaling: Accurate 4-Bit Weight Formats for INT8 Matrix Units"
url: "https://arxiv.org/abs/2611.00486"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Shinyoung Kang, Junhyung Ahn, Yujun Kim, Jungho Park]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer, moe]
methods: [NVFP4, MXFP4]
tech: [low-bit-4, microscaling-formats, weight-only, calibration-free]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
4-bit 量子化を **INT8 × INT8 の matrix unit(多くの HW で最速パス)で動かす** 際、現行の NVFP4/MXFP4 は per-block partial-sum scaling か FP16 変換を要求する。本論文は「どの程度の精度低下で避けられるか」を定式化:**row scale × INT block multiplier × INT code の 3 段構成で、最大積が ≤127 ならば 1 つの INT8 GEMM + 1 rescale per output にそのまま収まる**。134 フォーマットを一斉スイープした結果、doubled E2M1 code + multiplier 1..10(INT8 限界)が最適近傍にあり、INT8 activation + calibration-free rounding 設定で **8-wide blocks(4.51 bit)が NVFP4(4.5 bit、scale search 併用)を 8 モデル中全 8 で上回る** (4 family、最大 125B MoE 含む、paired interval 有意)。

## 手法
- **Integer-exact microscaling fmt**:weight = row_scale × int_multiplier × int_code。
- 最大積 ≤127 の制約下で INT8 GEMM に完全一致展開(余分な partial-sum scaling 不要)。
- 整数 multiplier(1..10)が float block scale の "ideal" に近いポイントを捉えられる解析を提示。
- Doubled E2M1 code(E2M1 を 2 倍精度に展開)と multiplier 1..10 の組み合わせで 4.51 bit を達成。
- **Calibration-free rounding** + INT8 activation で動作。

## 評価
- 対象モデル: 4 family × 8 モデル(最大 125B MoE)
- ビット幅: 4.51 bit(8-wide block) vs NVFP4 の 4.5 bit
- 精度劣化: **全 8 モデルで NVFP4 (with scale search) 上回る**、paired interval 有意
- スループット: INT8 matrix unit で直接動作 → FP16 変換や partial-sum scaling のコストを削減

## 既存手法との差分
- NVFP4(E4M3 scale)/ MXFP4(E8M0 scale)は float scale 必須 → INT8 unit 側でのオーバーヘッド発生。
- 本手法は整数のみで scale を表現し、INT8 GEMM に完全一致 → 計算パス単純化。
- 同ビット幅で NVFP4 以上の精度を主張する初の結果(scale search なしでもベースの NVFP4 を上回る)。

## 注目度コメント
Hiroya focus **NVFP4** 周辺の重要対抗手法。NVFP4 が Blackwell/Rubin に強く紐づくのに対し、こちらは INT8 unit(Hopper 以前、ARM Cortex-X シリーズ、AMD Instinct 等)を主戦場とするため、HW 市場でのポジショニングが補完的。火曜定例では [[items/2026-W50-012-paper-chalice-fp4|CHALICE]] / [[items/2026-W50-013-paper-quantforge-mxfp4|QuantForge]] と並べて「FP4 fmt 周辺の最適化 3 本」として紹介できる。
