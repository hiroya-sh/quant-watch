---
id: "2026-W50-002"
type: github
subtype: library
title: "NVIDIA/TensorRT-LLM: v1.4.0rc5"
url: "https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.4.0rc5"
discovered: "2026-12-07"
published: "2026-12-02"
repo: "NVIDIA/TensorRT-LLM"
release_tag: "v1.4.0rc5"
models: [google/gemma-4, deepseek-ai/DeepSeek-V4, Qwen/Qwen3.5, moonshotai/Kimi-K2.7, MiniMaxAI/MiniMax-M3]
architectures: [transformer, moe, hybrid]
methods: [NVFP4, MXFP4, MXFP6]
tech: [low-bit-fp4, low-bit-fp8, kv-cache-quant, moe-quant, sparse-attention, speculative-decoding, trtllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約
TensorRT-LLM v1.4.0rc5(2026-12-02)は Rubin/Blackwell 系(SM10x/SM107/SM120)向けの Modeling V2 ターゲットが一気に 10 以上追加された超大型 rc。Kimi K3.1 Pro(MXFP4/NVFP4)/ Kimi K3(NVFP4)/ Inkling 2 / GLM-5.3-Flash(NVFP4 + block-FP8)/ Qwen3.8-Flash-Next(FP8/NVFP4)/ MiniMax-M3.1-Flash / DeepSeek-V4.1(SM107 decode)/ Gemma4-E4B(MTP + XQA)/ Mistral native が対象。**FP4 MLA に dense block reuse + 4× decode kernel** を入れ SM100/SM103 で有効化、**MXFP8 FC1+FC2 融合 CuTe DSL MoE**(Rubin 向け)、DeepSeek-V4.1 向け MXFP4 Engram テーブル、**INT8 KV cache の XQA multi-block mode** を追加。sparse attention 系も RocketKV / PrimTS / QSA が KV cache manager V2 対応になる。既知問題として FP8 KV cache + 64-token KV ブロックで Qwen3.5 MoE が B200/GB200/B300/GB300 でハングする可能性あり。

## 量子化関連の変更点
- 新規対応手法/フォーマット:
  - **FP4 MLA**:dense block reuse + 4× decode kernel + dispatcher(#21313)、SM100/SM103 で有効化。DeepSeek-V4.1 FP4 decode の肝。
  - **MXFP8 fused FC1+FC2 CuTe DSL MoE**(Rubin、#21589/#21706)、Kimi K3 shared experts を SM107 MXFP8 FC12 カーネルで実行(#21959)。
  - **MXFP4 Engram tables for DeepSeek-V4.1**(#22414)、MXFP4 FP8 MoE の TMA descriptor に合わせて次元調整し NVFP4 activation layout を保持(#22340/#21220)。
  - **INT8 KV cache XQA multi-block mode**(#22216)、Apertus 1.5 で Rubin 向け INT8 Sage Ulysses の未対応ケースをスキップ(#22482)。
  - **DeepSeek-V4.1 small-M FP8/MXFP8 GEMM**:BF16 weight conversion + swapped operands + packed index queries + SwiGLU 出力。
  - BF16 weight → PLE テーブル(#22473)、native NVFP4 MTP weights 読込、TRTLLM-Gen BF16 MoE 対応(#19949/#22238)。
- 既存手法の改善:
  - **MoE 高速化**:wider NVFP4 permute copy、Triton FP8 MoE on Hopper、pooled NCCL-EP dispatch(#22602/#21250/#22027)。
  - **Sparse attention**:RocketKV + skip-softmax attention を KV cache manager V2 で対応(#21555/#21553)、PrimTS/QSA の decode scorer 高速化(#21825/#22274/#22477/#22319)、opt-in cascade attention for wide beam search(#21738)。
  - **Speculative decoding**:logits_bias 対応(#22581)、DSpark ancestral draft sampling + block verification + drafter context on prefix hits(#21478)、draft_len_schedule for DSpark(#22022)、MiniMax-M3 DSpark drafter の KV cache を target manager にホスト(#21363、disaggregated serving 対応)、vocab-parallel argmax + 融合 draft head(#22007/#22057/#22058)、KDA/GDN MTP replay(#19848/#19586)。
- 対応モデル拡張:
  - **Kimi K3.1 Pro**(MXFP4+NVFP4、GB300/Vera Rubin)(#22660)、Kimi K3 NVFP4 SM107 4 ターゲット(#21996/#22175/#22247)。
  - **Inkling 2 family + Inkling-2-Small**(#22627)。
  - **GLM-5.3-Flash**(NVFP4 + block-FP8 TP4 on SM10x、FP8 on SM103)(#21019/#22082/#22621)、GLM-5.3-NVFP4 を SM103 TP8 low-latency ターゲットへルーティング(#22651)。
  - **Qwen3.8-Flash-Next**(FP8 on GB300 + NVFP4 on SM107)(#21621/#22552)。
  - **MiniMax-M3.1-Flash**(Rubin SM107 最適化を Modeling V2 に移植、#22261)、**MiniMax-H3 + FastH3 video models**(opt-in Modeling V2、#22633)。
  - **Gemma4-E4B MTP using XQA on SM120**(#22515)、Gemma4 decode fusions(norm/RoPE 融合 + FP8 input quantization + PLE tail + assistant head、#22497)、sliding-window scratch reuse(#20971)。
  - **DeepSeek-V4.1 SM107 decode**(#22694)、static EPLB for DeepSeek-R1(#22282)、DeepSeek-V3/Qwen3.5 MoE VL for MX(#22136/#22135)。
  - **Mistral-native serving**(Tekken tokenizer 修正 + guided decoding + mistral-common rendering、#22185)。

## 影響範囲
- ユーザ視点の変化:
  - **NVFP4 が主要 frontier モデル(Kimi K3.1 Pro / GLM-5.3-Flash / Qwen3.8-Flash-Next / Inkling 2)に一気に展開**。vLLM の NVFP4 展開と足並みが揃い、Blackwell/Rubin 世代での量子化推論が本番ラインに乗った。Hiroya focus の **gemma-4** も MTP + XQA SM120 + decode 融合で完全サポート。
  - FP4 MLA の実運用 kernel 揃うことで DeepSeek-V4.1 の FP4 decode が本格スケール。
  - **既知問題**:Qwen3.5 MoE + FP8 KV cache(64-token block)で B200/GB200/B300/GB300 がハング/corruption、GLM-5.3-Flash NVFP4 が GB200 TP4 で 20 分超の weight load、GLM-5.2 NVFP4 TP8 MTP(B300/GB300)が `modeling_v2='require'` で初期化失敗(auto は native path に fallback)。本番投入前に要確認。
- API/CLI 変更の有無:
  - **BREAKING**: `media_io_kwargs` の `format`/`device` を削除(画像=PIL / 動画=uint8 がデフォルト、#22334)。Qwen-VL mRoPE position 向けに image embeddings と grid を一緒に渡す仕様に変更(disaggregated serving 向け、#22328)。
  - BREAKING: 旧 compat shims 削除、`ModelLoader.load()` 簡略化(#22257/#20711)、modeling_v2 を `_torch/_experimental` から昇格(#22286)。
  - `cuda_graph_config.sampling_variants` 追加(sampling variant の capture 範囲を制御、#21887)、disaggregated coordinator の server list 公開(#21404)。

## 注目度コメント
Hiroya focus の **NVFP4 / gemma-4 / moe-quant / kv-cache-quant**(FP8 KV cache + INT8 KV cache XQA)が全て 1 rc に集約。TurboQuant/PolarQuant/QJL の engine 側統合は本 rc でも見えないが、**NVFP4 が主要 frontier モデルに正式対応**という事実単体で今週の engine 側ハイライト。火曜定例で GPTQModel v7.14.0 と対にして「量子化 formats の最先端が揃った週」として扱える。
