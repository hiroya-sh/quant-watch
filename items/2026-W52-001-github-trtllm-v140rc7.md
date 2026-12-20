---
id: "2026-W52-001"
type: github
subtype: library
title: "NVIDIA/TensorRT-LLM: v1.4.0rc7"
url: "https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc7"
discovered: "2026-12-21"
published: "2026-12-15"
repo: "NVIDIA/TensorRT-LLM"
release_tag: "v1.4.0rc7"
models: [moonshotai/Kimi-K2.7, deepseek-ai/DeepSeek-V4, mistralai/Mistral-Medium-3.5, zai-org/GLM-5.2, MiniMaxAI/MiniMax-M3, Qwen/Qwen3.5, nvidia/Nemotron, meta-llama/Llama-4]
architectures: [transformer, moe, hybrid]
methods: [TurboQuant, NVFP4, MXFP4, MXFP6]
tech: [kv-cache-quant, moe-quant, low-bit-fp4, low-bit-fp8, mixed-precision, trtllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約

TRT-LLM v1.4.0rc7 は **TurboQuant cold-page KV フォーマットに「fractional bits」2.5/3.5 を追加** (#22622)、W51 rc6 の `TurboQuant cold-page KV cache 圧縮フォーマット` をさらに細粒度ビット幅に拡張。合わせて **Qwen4-35B-A3B の RTX PRO 6000 recipe (#23476/23477)**、**Nemotron shortcut + NVSA sparse attention + GDP recurrent + shortcut MoE Modeling V2 (#22978)**、**DeepSeek-V4.1-Flash の 4×SM120 (RTX PRO 6000) ターゲット (#23629/23500)**、**Kimi K3 NVFP4 Helix16 Rubin (SM107) 超低レイテンシ生成 (#22512)**、**MiniMax-H3 の pre-quantized NVFP4/FP8 Modeling V2 loader (#21089)** を同時投入。

## 量子化関連の変更点

- **新規対応手法/フォーマット**:
  - **TurboQuant cold pages: fractional bits (2.5/3.5)** (#22622, by @lfr-0531) — W50 の GPTQModel runtime softmax-attn KV / W51 の rc6 cold-page プロトタイプに続く TurboQuant の **engine 第3段階**。ビット幅を整数以外にも拡張、cold page ごとの圧縮粒度を細かく調整可能に。
  - **DeCo-Attention: MXFP8 QK + 分離 bases + Q/K smoothing + 256-channel NVFP4 compensation on Blackwell** (#23662) — rc6 の DeCo-Attention 拡張。
  - **Mooncake pool pages を KV cache cold-page codec で格納** (#22566) — TurboQuant cold-page が外部 KV transfer backend (Mooncake) にも適用。
- **既存手法の改善**:
  - GLM-5 (DSA + FP8 block-scale MoE) を SM90 for MX で正式サポート (#22499)
  - FlashInfer Triton custom-mask prefill + FP8 KV cache で compute-dtype QKV を保持 (#23359)
  - Qwen3.8-Flash-Next NVFP4 decode kernel の cluster-exit race fix (#22994)
  - MegaMoE SM103 Low-M tcgen05 FC1/FC2 + CuTe DSL MXFP8 autotune (#23299, #23303)
  - Blackwell SM103 MoE で NVFP4 共有 MoE core を V1/Modeling V2 間で統一 (#23418/23656)
- **対応モデル拡張**:
  - Qwen4-35B-A3B (W51 の HF model wave と engine 側対応が同期)
  - DeepSeek-V4.1-Flash (RTX PRO 6000 SM120 4-GPU)
  - Kimi K3 (Rubin SM107, Helix16 ultra-low-latency NVFP4)
  - MiniMax-H3 (video gen, pre-quantized NVFP4/FP8 loader)
  - Nemotron Shortcut (NVSA + GDP + shortcut MoE)
  - Inkling-2-Small を 1×GB300 tray で serve (#22628)
  - Kimi K3.1 Pro MXFP4 GB300 post-merge perf-sanity (#23355)

## 影響範囲

- **ユーザ視点の変化**: TurboQuant の細粒度 bit 設定 (2.5/3.5 bit) で cold page ごとに最適化余地が増加。Qwen4-35B-A3B と DeepSeek-V4.1-Flash-1214 (12-14 公開) を RTX PRO 6000 クラスで NVFP4 サーブ可能。
- **API/CLI 変更の有無**: `openai>=1.108.1` 必須 (BREAKING #21146)、`lark/omegaconf/optimum/llist/pydantic-settings` 未使用パッケージ削除 (BREAKING #23382)、`/health, /version, /v1/models` を system router 経由に変更 (BREAKING #21448)、Modeling V2 target の undeclared engine features 拒否 (BREAKING #22291)、DSpark block reuse 拒否 + host tier (BREAKING #23165)、DeCo-Attention compensation channels + sampling budgets 公開 (BREAKING #22970)、LoRA の load-time rejection (BREAKING #23801)。gRPC 経由の external engine (TLLM_ENGINE_ENDPOINT) 対応 (#23555/23628/23772/23764)。
- **既知の問題** (release notes より): Mistral Large 4 NVFP4 TP4 の NFS 読み込みが~1時間、GLM-5.2 NVFP4 の Slurm 下 NCCL エラー、GLM-5.3-Flash NVFP4 の GB200 TP4 EP1 で 20分超の読み込み、GPT-OSS-120B の 80GB GPU での OOM、Kimi K3 の suffix-automaton spec dec で精度低下、MOONCAKE KV transfer が NGC release container で未サポート。

## 注目度コメント

**最強推し**。focus method `TurboQuant` が engine 側で **W50→W51→W52 の 3 週連続着地**。W50 GPTQModel runtime 実装、W51 rc6 cold-page プロトタイプ、W52 rc7 で fractional bits (2.5/3.5) 細粒度化 → engine 定着フェーズが完全に進行。focus method `NVFP4` は Kimi K3 / MiniMax-H3 / Qwen4 まで Rubin/SM120 で展開、focus tech `moe-quant` は DeCo-Attention + MegaMoE SM103 で拡大。Hiroya の火曜定例の engine 動向トップ。
