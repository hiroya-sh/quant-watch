---
id: "2026-W50-006"
type: hf-model
title: "MiniMax-H3 quantization wave (INT4 / NVFP4 / AWQ / GPTQ)"
url: "https://huggingface.co/sfumato-ai/MiniMax-H3-INT4"
discovered: "2026-12-07"
published: "2026-11-30"
base_model: "MiniMaxAI/MiniMax-H3"
models: [MiniMaxAI/MiniMax-M3]
architectures: [hybrid, moe]
methods: [GPTQ, AWQ, NVFP4, GGUF]
tech: [low-bit-4, low-bit-fp4, low-bit-fp8, moe-quant, vllm-ready, llamacpp-ready]
priority: high
sources: [hf-models]
status: new
related: [2026-W50-002, 2026-W50-003]
---

## 日本語要約
MiniMaxAI/MiniMax-H3(MiniMax のハイブリッド系 video + text モデル、TRT-LLM v1.4.0rc5 で opt-in Modeling V2 対応)の量子化 wave が 7 本着地。筆頭は **sfumato-ai/MiniMax-H3-INT4**(DL 119,450 / Likes 18、GPTQ タグ)と **sfumato-ai/MiniMax-H3-NVFP4**(DL 52,692 / Likes 6、AWQ+GPTQ+NVFP4 複合タグ)。TextEncoder だけを切り出した ComfyUI 用 int8(ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants)、fused turbo int8 + convrot(10e0/minimax-h3-fused-turbo-int8-convrot)、GGUF(beardedTechExec/MiniMax-H3-GGUF)、pi-H3-1.5-2Step DWD の MNN 版(evankuo)まで多様。NVFP4 + INT4 + INT8(ComfyUI Text Encoder)で用途別に棲み分け。

## 量子化仕様
- ベースモデル: MiniMaxAI/MiniMax-H3(MiniMax の次世代 hybrid / MoE、TRT-LLM の opt-in Modeling V2 / sglang [AMD] minimax gfx950 sparse attn + NVFP4 KV + DSpark verify kernel 対応)
- 量子化手法:
  - **GPTQ INT4**:sfumato-ai/MiniMax-H3-INT4(DL 119k で wave 筆頭)
  - **NVFP4(+ AWQ/GPTQ 複合タグ)**:sfumato-ai/MiniMax-H3-NVFP4(DL 52k)、RationallyPrime/Minimax-h3-Singularity-ref2va-v2-NVFP4(カスタム系)
  - **INT8**:ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants(ComfyUI 用 TextEncoder 単体)、10e0/minimax-h3-fused-turbo-int8-convrot(fused turbo + convolution rotation)、evankuo/MiniMax-H3-pi-H3-1.5-2Step-DWD-MNN(MNN 推論向け)
  - **GGUF**:beardedTechExec/MiniMax-H3-GGUF
- ビット幅: 4-bit(GPTQ INT4 / NVFP4 / NVFP4+AWQ)/ 8-bit(INT8 ComfyUI, turbo convrot, MNN)
- 量子化対象: weight(dominant)/ AWQ/GPTQ 複合タグあり → activation ハンドリングは engine 依存
- ファイルフォーマット: safetensors(INT4/NVFP4)、safetensors + ComfyUI node 形式、GGUF、MNN

## 精度報告(あれば)
- sfumato-ai カード群は TRT-LLM / sglang の MiniMax-H3 公式 Modeling V2 ターゲットに合わせた NVFP4 + GPTQ INT4 を推奨。精度数値は engine 側ベンチ(TRT-LLM rc5 / sglang 1.0.0)参照。

## ダウンロード/利用状況
- 2 本で合計 DL 170k、Likes 24。INT4(GPTQ)が NVFP4 より倍速で伸びており、「まだ Blackwell/Rubin を持たないユーザが先に INT4 で触る」流れを反映。
- MiniMax-H3 は VLM/video 系の受け皿として [[items/2026-W50-002-github-trtllm-v140rc5|TRT-LLM v1.4.0rc5]] と [[items/2026-W50-003-github-sglang-v100|sglang v1.0.0]] が同週にサポートを本格化。

## 注目度コメント
Hiroya focus(NVFP4 / moe-quant / vllm-ready)に該当。video + text ハイブリッドモデルで NVFP4 配布が出揃った初のケースで、engine 側(sglang [AMD] gfx950 sparse attn + NVFP4 KV + DSpark verify kernel、TRT-LLM opt-in Modeling V2)と足並みが揃った。Qwen4-35B-A3B wave に続く「NVFP4 配布が先行する」週の 2 本目。
