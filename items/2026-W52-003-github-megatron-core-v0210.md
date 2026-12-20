---
id: "2026-W52-003"
type: github
subtype: library
title: "NVIDIA/Megatron-LM: core_v0.21.0"
url: "https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.21.0"
discovered: "2026-12-21"
published: "2026-12-17"
repo: "NVIDIA/Megatron-LM"
release_tag: "core_v0.21.0"
models: [deepseek-ai/DeepSeek-V4, moonshotai/Kimi-K2.7, zai-org/GLM-5.2, nvidia/Nemotron]
architectures: [transformer, moe, hybrid]
methods: [NVFP4, MXFP4, MXFP6]
tech: [moe-quant, kv-cache-quant, low-bit-fp4, low-bit-fp8, mixed-precision]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約

Megatron-LM core_v0.21.0 (2026-12-17) は MoE / parallelism / FSDP の **NVFP4・MXFP8 大規模対応**を進めた major release。**NCCL EP が packed THD で NVFP4 forward dispatch + backward combine (#8458, #8580)**、**FlashInfer MoE が per-token NVFP4 squared-ReLU/SwiGLU 対応 + RL と generation で同じ MXFP8/NVFP4 kernel 共有 (#8262, #7798)**、**Megatron-FSDP v2 が MXFP8 parameter all-gather (#7907) + MFSDP ShortcutMoE/MTP ラップ** を投入、**DeepSeek-V4 向け MXFP8 grouped output + deterministic + MTP distillation** と **shortcut MoE inference overlap (TP>1 + MXFP8)** が加わる。Megatron-FSDP v2 は Nemotron 576×GB300 で Torch FSDP 比 **10% 高速**を計測。

## 量子化関連の変更点

- **新規対応手法/フォーマット**:
  - **NCCL EP packed THD**: FP4 モデルの fused grouped GEMM で tokens を **forward は NVFP4 で dispatch**、**backward の gradients を NVFP4 で combine** (#8458, #8580)。NVFP4 を純粋な通信フォーマットとしても採用。
  - **FlashInfer MoE per-token NVFP4**: squared-ReLU と SwiGLU experts を per-token NVFP4 で推論、RL training と generation で同じ MXFP8/NVFP4 routed expert kernel を共有 (#8262, #7798)。
  - **MXFP8 output projection**: FP4 モデルの LM head を MXFP8 で動作、Transformer Engine fused cross-entropy が MXFP8 grad を直接 head に返して量子化ステップを省略 (#8582, #8590)。
  - **Megatron-FSDP v2 MXFP8**: parameter all-gather の MXFP8 サポート (`parameter_group.py#L348` 経由) + EP overlap + PP compatibility + per-token gradient norm (#7711)。
- **既存手法の改善**:
  - MoonEP 一時的 expert replication で HybridEP ランク間の負荷均衡 (#7450)
  - Global-batch quantile balancing で microbatch 間 histogram 統合 (#7394)
  - Mixture-of-Kittens (MoK) が padding token skip + router+MoE megakernel の TE CUDA graph 一体 capture (#8654)
  - Grouped GEMM が TE MoE layer の default 化、SequentialMLP 廃止 (#9071)
  - **KDA (Kimi Delta Attention) layers** が GLM-style two-stage gates + optional BF16 projections during FP8 training (#7054)
  - **DSA over GQA**: learned indexer で top-k key 選択 (full QK material 化なし) (#7156, #7152)
  - **KPool indexing for DSA**: group pooling + 選択 group の token index 展開、packed sequence で document boundary ごとに pool 再起動 (#7522)
  - **mHC** (manifold-constrained hyper-connections): FP32 residual mixing + average output stream + full activation recomputation (#7521)
  - **MTP distillation**: token cross-entropy と base model の予測 KL 独立重み付け (#8639)
- **対応モデル拡張**:
  - **DeepSeek V4**: TE BatchedLinear で BF16 / MXFP8 grouped output projection、fused sparse attention の backward reconstruction (#7971, #8399)
  - Shortcut MoE Inference Overlap: TP>1 + MXFP8 (#8257, #9491, #9598)
  - Deterministic DeepSeek V4: stable top-k + deterministic attention/indexer gradients + fused Gated DeltaNet + pinned cuDNN cuTile kernel config (#7708, #8194, #7697, #7769, #9262, #9497)

## 影響範囲

- **ユーザ視点の変化**: training/inference 共に NVFP4・MXFP8 が「通信・パラメータ gather・activation・gradient・LM head」まで全層で揃った最初の release。MFSDP v2 で MXFP8 training recipe が Torch FSDP を凌駕、Nemotron / DeepSeek V4 / Kimi Delta Attention の NVFP4 training が frontier scale で成立。
- **API/CLI 変更の有無**: SequentialMLP 廃止 (grouped GEMM が default)、Torch FSDP backend の廃止予告。HybridModel configuration lists で decoder layer / PP split / MTP head を明示定義。

## 注目度コメント

**最強推し**。focus method `NVFP4` が **training の全データフロー (dispatch / combine / all-gather / LM head / MoE expert / RL rollout)** に行き渡る初のメジャー release。focus tech `moe-quant` は MoonEP / global-batch quantile balancing / MoK / FlashInfer MoE per-token NVFP4 と ×5 の軸で改善。NVIDIA 自身の training engine 側で NVFP4 end-to-end が成立 = NVFP4 trained model の供給 pipeline が完成し、W50-W52 の engine 側 NVFP4 serving (TRT-LLM/vLLM/sglang/llama.cpp) と直結する。
