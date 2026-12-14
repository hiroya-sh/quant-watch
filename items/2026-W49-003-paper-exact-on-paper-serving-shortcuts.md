---
id: "2026-W49-003"
type: "paper"
title: "Exact on Paper: Which LLM Serving Shortcuts Flip Graded Answers, Measured Against the Noise of Reordering the Same Requests"
url: "https://arxiv.org/abs/2611.29663"
discovered: "2026-11-30"
published: "2026-11-22"
authors: [Sharven Rane]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, low-bit-fp8, faithfulness-eval]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

vLLM で 4B instruct を 1 モデル用意し、prefix caching / chunked prefill / speculative decoding / FP8 KV などの **9 "exact" feature** を単独で有効化し、3,380 req × 5 benchmark を採点。**7 feature は再並び替え floor (1.72%) 内に収まる**が、**FP8 KV は 3.36% を flip** (95% CI 2.80-3.96) し、exact とは言えないことを示した。

## 手法

- 1 モデル × 9 single-feature config × 5 replica (reference)、各 3,380 req 採点
- Restart floor (fresh process) と scheduling floor (同リクエスト順序違い) を基準に比較
- 「accuracy は 1pt 以内でも、個別 req の正解/不正解は flip しうる」観点

## 評価

- 対象モデル: 4B instruct (vLLM)
- 評価: 5 benchmark × 3,380 req の graded flip rate
- 主結果: 7 exact feature の flip rate は floor 内、FP8 KV のみ **3.36%** flip (floor 1.72% の約 2 倍)

## 既存手法との差分

W47 の Quantization Noise Floor (2611.15671) の **serving 層版**。W47 は engine/restart/batch/kernel drift だったが、本論文は exact feature と FP8 KV を同じ scale で測定。**FP8 KV は accuracy-aggregate で測ると「exact」に見えるが、実は 2× floor を超える**。

## 注目度コメント

**focus = kv-cache-quant** に直撃。「fp8-kv-cache は vLLM の ground truth」(priorities.yml) の前提で製品投入する前に、**req-level flip を計測する枠組み**として読むべき。W47 Noise Floor とペアで火曜定例の方法論枠に。
