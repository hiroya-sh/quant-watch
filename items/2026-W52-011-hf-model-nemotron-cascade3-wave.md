---
id: "2026-W52-011"
type: hf-model
title: "Nemotron-Cascade-3 / Nemotron-3.5 W52 community wave (13 variants, 10k DL)"
url: "https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF"
discovered: "2026-12-21"
published: "2026-12-14"
base_model: "nvidia/Nemotron-Cascade-3"
models: [nvidia/Nemotron-Cascade-2, nvidia/Nemotron]
architectures: [transformer, moe, hybrid, mamba]
methods: [NVFP4, MXFP4, GGUF]
tech: [weight-only, moe-quant, low-bit-fp4, low-bit-fp8, llamacpp-ready]
priority: normal
sources: [hf-models]
status: new
related: []
---

## 日本語要約

NVIDIA Nemotron ファミリーの新派生 **Nemotron-Cascade-3-30B-A3B** と **Nemotron-3.5-Lightning-30B-A3B / Bolt-74B-A9B** の量子化 wave が本週着地。**0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF (DL 5,512, LK 6)** と **PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF (DL 4,469)** が wave 牽引、NVFP4 系は Topurrra/Nemotron-3.5-Lightning-30B-A3B-NVFP4-VKLM (DL 34)、JoaoZaokk/Nemotron-Cascade-3-30B-NVFP4-Cassandra (DL 20)、Bolt-74B-A9B-NVFP4-Cassandra (DL 11) と小規模ながら多モデル跨ぎ。TRT-LLM v1.4.0rc7 (本週 W52-001) の **Nemotron shortcut on Modeling V2 with NVSA sparse attention + GDP recurrent + shortcut MoE (#22978)** と engine 側対応が同期。

## 量子化仕様

- **ベースモデル**:
  - **nvidia/Nemotron-Cascade-3-30B-A3B** (focus deprioritize 外 Nemotron、hybrid)
  - **nvidia/Nemotron-3.5-Lightning-30B-A3B** (Lightning 系: inference 最適化)
  - **nvidia/Nemotron-3.5-Bolt-74B-A9B** (Bolt 系: 74B-A9B MoE)
  - **nvidia/Nemotron-3.5-Decision-8B** (Decision 系: 判断特化)
  - **nvidia/Nemotron-3.5-Super-VL-120B-A12B** (Vision-Language)
- **量子化手法 (代表例)**:
  - **0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF** (DL 5,512, LK 6): **FiskQ** 形式 GGUF
  - **PatriotOSS/Patriot-Nemotron-Cascade-3-30B-A3B-GGUF** (DL 4,469): MXFP4 GGUF variant
  - **Topurrra/Nemotron-3.5-Lightning-30B-A3B-NVFP4-VKLM** (DL 34): **VKLM 形式** NVFP4
  - **JoaoZaokk/Nemotron-Cascade-3-30B-NVFP4-Cassandra** (DL 20): **Cassandra 形式** NVFP4
  - **JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-NVFP4-Cassandra** (DL 11)
  - **jakejb53/NVIDIA-Nemotron-3.5-Decision-8B-FP8** (DL 4, LK 1): 公式 FP8 派生
  - **amanwalksdownthestreet/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-exl3-4.66bpw-optimized**: VL 系 EXL3
  - **Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit** / **MLX-3bit**
  - **Xylolabs/Nemotron-3-Nano-4B-GGUF** (旧 3 系の継続)
- **ビット幅**: 3-8 bit (MLX 3/6bit, GGUF MXFP4/NVFP4, EXL3 4.66bpw, FP8)
- **量子化対象**: weight + (Bolt は MoE expert gate/up)
- **ファイルフォーマット**: GGUF, MLX, EXL3, safetensors (NVFP4/FP8), FiskQ / VKLM / Cassandra の独自 format

## 精度報告

派生側 benchmark 公開なし。NVIDIA 公式 FP8 (Decision-8B) のみ正規配布。

## ダウンロード/利用状況

- 13 派生 / 10,050 DL (FiskQ + PatriotOSS GGUF が 95% 占有)。
- engine 側:
  - **TRT-LLM v1.4.0rc7**: Nemotron shortcut on Modeling V2 with NVSA sparse attention + GDP recurrent + shortcut MoE (#22978)
  - **Megatron-LM core_v0.21.0**: Nemotron 576×GB300 で Megatron-FSDP v2 が Torch FSDP 比 10% 速
- **新フォーマット集結**: FiskQ / VKLM / Cassandra は本週初出、taxonomy 候補として記録。

## 注目度コメント

focus deprioritize で意図的に Nemotron を bump しない方針だが、**Nemotron-Cascade-3 と 3.5-Lightning/Bolt の 2 系統が同週着地 + engine 2 本 (TRT-LLM rc7 + Megatron-LM core_v0.21.0) で対応という同期性**が高く、監視継続が有益。Hiroya 判断で focus 入れ替え検討材料。
