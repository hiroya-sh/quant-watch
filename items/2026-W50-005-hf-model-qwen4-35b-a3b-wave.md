---
id: "2026-W50-005"
type: hf-model
title: "Qwen4-35B-A3B quantization wave (795 derivatives, DL >3.7M)"
url: "https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8"
discovered: "2026-12-07"
published: "2026-12-01"
base_model: "Qwen/Qwen4-35B-A3B"
models: [Qwen/Qwen3.6]
architectures: [moe]
methods: [GGUF, NVFP4, AWQ, GPTQ, EXL3]
tech: [low-bit-fp8, low-bit-fp4, low-bit-4, moe-quant, vllm-ready, llamacpp-ready]
priority: high
sources: [hf-models]
status: new
related: [2026-W50-002, 2026-W50-003, 2026-W50-004]
---

## 日本語要約
W50 窓最大の HF モデル wave。**Qwen4-35B-A3B(32B 総パラメータ、3B active の MoE)が公式リリースされ**、関連派生量子化配布が 795 個 / 累計 DL 3.7M 超に膨張。公式は **Qwen/Qwen4-35B-A3B-FP8**(DL 62,978 / Likes 554)が中心、コミュニティ側は ggml-org/Qwen4-35B-A3B-GGUF(DL 1.12M / Likes 106)、synthetic0x/Qwen4-35B-A3B-Heretic-GGUF(1.05M / 134)、kaushikvira/Qwen4-35B-A3B-nvfp4-basalt(114k / 21)、mlx-community/Qwen4-35B-A3B-oQ4e-mtp(66k / 167、MTP つき 4-bit MLX)、prithivMLmods/Qwen4-35B-A3B-GGUF(NVFP4+quantized タグ、DL 63k)などが並ぶ。NVFP4 / FP8 / GGUF / MLX / Uncensored / Abliterated / Heretic の全方向で派生が同一週に揃った。W36 の Qwen3.8-Flash-Next 以来の規模感。

## 量子化仕様
- ベースモデル: Qwen/Qwen4-35B-A3B(Qwen 第 4 世代の MoE、総 ~35B / active 3B、`-A3B` 命名)
- 量子化手法:
  - **公式 FP8**: Qwen/Qwen4-35B-A3B-FP8(block-scaled、likes 554 でこの wave の人気トップ)
  - **GGUF (Q4/Q6/Q8/Q4_K_M 等)**: ggml-org/Qwen4-35B-A3B-GGUF(公式 ggml-org 配布、"old" 版も残存: DL 274k)、synthetic0x/Qwen4-35B-A3B-Heretic-GGUF(抜き検閲版)、Xylolabs / ngquocvinh / KarLexAI / IsValorum 他多数
  - **NVFP4**: kaushikvira/Qwen4-35B-A3B-nvfp4-basalt(basalt は Qwen3.8 系で見た NVFP4 variant 名称、W50 で続く)、RadixArk/Qwen4-35B-A3B-NVFP4、Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt、noctem-alveare/Qwen4-35B-A3B-NVFP4-GGUF(NVFP4 を GGUF ラッパーに)
  - **MLX**: mlx-community/Qwen4-35B-A3B-oQ4e-mtp(MTP 付き 4-bit、DL 66k で MLX wave のトップ)、同 oQ6e-mtp(DL 20k)
  - **Uncensored / Abliterated / Heretic**: synthetic0x, IsValorum, miaomiao1233(Q8-GGUF)、aurel92, haipm1998, mondk 他
- ビット幅: FP8(公式)/ 4-bit(GGUF, NVFP4, MLX oQ4e)/ 6-bit(MLX oQ6e)/ 8-bit(MLX 8bit, Q8-GGUF)
- 量子化対象: weight(主)/ FP8 KV は engine 側(sglang/TRT-LLM)で opt-in
- ファイルフォーマット: GGUF(dominant)/ safetensors FP8 / NVFP4 safetensors / MLX

## 精度報告(あれば)
- 公式 Qwen/Qwen4-35B-A3B-FP8 カードは block-scaled FP8 を標準として扱う記述。coummunity 派生は精度報告ばらつく。
- mlx-community/Qwen4-35B-A3B-oQ4e-mtp は MTP(speculative draft)込みの 4-bit MLX、Mac Studio 系で想定実行。

## ダウンロード/利用状況
- 累計 DL(ggml-org 2 系統 + synthetic0x + prithivMLmods + Qwen 公式 + kaushikvira + mlx-community oQ4e)で 2.7M 超。公式 FP8 は Likes 554 で今週の HF モデル人気トップ。
- Qwen4 系がついに公式 FP8 を同時配布するルーチン(W36 Qwen3.8-Flash-Next / W43 以降の各 Flash と同パターン)に完全に乗った。

## 注目度コメント
Hiroya focus(NVFP4 / moe-quant / vllm-ready)に該当。TRT-LLM v1.4.0rc5(Qwen3.8-Flash-Next 対応)と sglang v1.0.0(paged-experts for int4 Qwen3-30B-A3B)と同時着地。**Qwen4-35B-A3B は Qwen の MoE 系列として「35B 総 / 3B active」のサイズ戦略を続投**、NVFP4 / FP8 / MLX MTP / GGUF が同週に公式 × community 両面で出揃ったため、評価実験の起点として扱いやすい。[[items/2026-W50-003-github-sglang-v100|sglang v1.0.0]] の paged-experts 改善と組み合わせると 5070 Ti クラス 1 GPU で Q4_K_M + int4 推論が実用域。
