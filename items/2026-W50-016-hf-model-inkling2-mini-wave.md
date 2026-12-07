---
id: "2026-W50-016"
type: hf-model
title: "Inkling-2-Mini quantization wave (98 derivatives, DL >110k)"
url: "https://huggingface.co/metazero/Inkling-2-Mini-pi-adapted-GGUF"
discovered: "2026-12-07"
published: "2026-12-01"
base_model: "Inkling-2-Mini"
models: []
architectures: [transformer]
methods: [GGUF, NVFP4, EXL3]
tech: [low-bit-fp4, low-bit-4, llamacpp-ready, vllm-ready]
priority: high
sources: [hf-models]
status: new
related: [2026-W50-002, 2026-W50-003, 2026-W50-004]
---

## 日本語要約
今週 2 番目の規模の HF モデル wave。**Inkling-2-Mini**(26B 級)の派生量子化が 98 本、累計 DL 110k 超。TRT-LLM v1.4.0rc5 で Inkling 2 family + Inkling-2-Small Modeling V2 対応(#22627)、sglang v1.0.0 で Inkling 2 MoE routing + quantization + grouped GEMM(#50525)、llama.cpp v1.1.1 で NVFP4 pass-through(#33062)+ DFlash2 draft head(#33073)、と engine 3 本が同時に正式サポート化。配布側は metazero/Inkling-2-Mini-pi-adapted-GGUF(DL 18k)、mradermacher の NSFW uncensored i1-GGUF(8.9k)、prithivMLmods の pi-adapted-preview-GGUF(5.9k)、abliterated-GGUF(3.3k)、3D-Coder-GGUF(2.5k)、各種 Basalt-Packs(lzty)、Kurhah3090(RTorney)、Unbound-AntiLoop(fingaz)。NVFP4 タグが大半を占め、engine との互換性を狙った配布。

## 量子化仕様
- ベースモデル: Inkling-2-Mini(26B 級、Inkling 2 family の mini 版)
- 量子化手法:
  - NVFP4 + GGUF(dominant): metazero / mradermacher / prithivMLmods / lzty / RTorney / fingaz / Tyne-kor 他多数
  - GGUF(pure quantized): N14QM/Inkling-2-Mini-3D-Coder-gguf、voodooquant/Eval-*(bartowski / unsloth / ji-farthing / AtomicChat 各系統)、omegathuns/Inkling-2-Mini-26B-Heretic-Uncensored-*
  - Basalt-Packs(lzty): 複数 quant プリセットをまとめた配布形式
- ビット幅: 主に 4-bit(GGUF Q4_K_M / NVFP4)
- 量子化対象: weight
- ファイルフォーマット: GGUF 大半、NVFP4 を GGUF ラッパー経由で配布するパターンが増加

## 精度報告(あれば)
- prithivMLmods の pi-adapted-preview / 3D-Coder / abliterated 系は model card で用途特化(pi 系、3D code、脱検閲)の説明あり。精度ベンチは engine 側 llama.cpp v1.1.1 + Inkling 2 NVFP4 pass-through 経由で評価可能。
- voodooquant の `Eval-*` 系は複数 bartowski / unsloth など別配布の評価用パッケージを再パッケージした形。

## ダウンロード/利用状況
- 98 派生で累計 DL 110k 超(上位 15 で DL 50k)。Qwen4-35B-A3B wave(DL 3.7M)の次点。
- [[items/2026-W50-002-github-trtllm-v140rc5|TRT-LLM v1.4.0rc5]] の Inkling 2 Modeling V2 + [[items/2026-W50-003-github-sglang-v100|sglang v1.0.0]] の MoE routing + [[items/2026-W50-004-github-llamacpp-b12857-b13030|llama.cpp v1.1.1]] の NVFP4 pass-through が揃い、engine 3 本同時サポート化は Qwen4 と並んで本週の双璧。

## 注目度コメント
Hiroya focus(NVFP4 / moe-quant / vllm-ready)に該当。Inkling 2 は TRT-LLM/sglang/llama.cpp が同週に揃ったことで「量子化された状態で評価実験できる」フロンティアモデルの選択肢が増えた。火曜定例では Qwen4-35B-A3B wave と並べて扱える。
