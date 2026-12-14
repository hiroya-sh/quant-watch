---
id: "2026-W50-013"
type: paper
title: "QuantForge: Discovering Residual Decompositions for MXFP4 Post-Training Quantization"
url: "https://arxiv.org/abs/2609.34680"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Qiulin Shang, Zhoutong Wu, Jie Hu, Kun Yuan]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: [GPTQ, MXFP4]
tech: [low-bit-fp4, ptq, outlier-handling, calibration]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
MXFP4(W4A4)PTQ は weight / activation / 段階間でエラーが絡み合うため難しい。LLM によるプログラム探索で多段量子化を "code" として探索するアイデアは存在するが、**perplexity だけで評価する黒箱探索は "なぜ改善したか" が見えない**。本論文は PTQ の構造上、**元の BF16 モデルが量子化版と同じ校正データ上で layer-for-layer で並走している** 事実を利用し、"paired BF16-MXFP4 twin" を guide として QuantForge を提案。局所 counterfactual control で候補説明を分離、runtime check で次の code edit が各発見に作用することを verify、各段の残余誤差を再測定。GPTQ を seed として、**HiRes**(geometric shaping + instruction 実装)を発見し、既存 MXFP4 PTQ を上回る。

## 手法
- **Paired BF16-MXFP4 twin**:量子化モデルと BF16 モデルを layer-for-layer で並走。
- **Local counterfactual control**:ある code edit が本当に効くか、同条件で有無を比較。
- **Runtime verification**:次の edit が各 finding(=「どこで何をすると誤差が減る」)に作用することを実行時に確認。
- **Stage-wise residual re-measurement**:各段の残差を再測定し、次段の explore を誘導。
- GPTQ を seed → **HiRes**(geometric shaping を統合した新アルゴリズム)を自動発見。

## 評価
- 対象モデル: MXFP4 標準セット(LLaMA/Qwen 系と推定)
- ビット幅: W4A4(MXFP4 の strict 設定)
- 精度劣化: 既存 MXFP4 PTQ より改善(HiRes)。詳細数値は本文。
- スループット: 推論側不変。

## 既存手法との差分
- LLM program search ベースの先行研究(perplexity のみで評価)に対し、**twin-guided discovery** で科学的に evident な改善方向を追う。
- GPTQ を seed として自動で HiRes(geometric shaping + instruction) を発見した点が novel。
- [[items/2026-W50-012-paper-chalice-fp4|CHALICE]] と並ぶ "MXFP4 PTQ 自動最適化" 論文。

## 注目度コメント
Hiroya focus **MXFP4 / NVFP4** 周辺の novel approach。[[items/2026-W50-012-paper-chalice-fp4|CHALICE]](凸最適化)と [[items/2026-W50-011-paper-integer-exact-microscaling|Integer-Exact Microscaling]](INT8 unit 変換)と並べると「同じ W4 低ビット領域を 3 つの違う方向から詰めた週」になる。Kun Yuan(北京大)チームの実装研究で、"program search で自動発見した HiRes" というストーリーは火曜定例でも伝えやすい。
