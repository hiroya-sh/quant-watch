---
id: "2026-W50-003"
type: github
subtype: library
title: "sgl-project/sglang: v1.0.0"
url: "https://github.com/sgl-project/sglang/releases/tag/v1.0.0"
discovered: "2026-12-07"
published: "2026-12-04"
repo: "sgl-project/sglang"
release_tag: "v1.0.0"
models: [google/gemma-4, Qwen/Qwen3.5, Qwen/Qwen3.6, deepseek-ai/DeepSeek-V4, moonshotai/Kimi-K2.7, zai-org/GLM-5.2]
architectures: [transformer, moe, hybrid]
methods: [NVFP4, MXFP4, GPTQ, AWQ]
tech: [low-bit-fp4, low-bit-fp8, kv-cache-quant, moe-quant, sparse-attention, speculative-decoding, vllm-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約
sglang が **v1.0.0 メジャーリリース**(2026-12-04)に到達。Gemma-4 on H200 で KV cache を FP8 にして(opt-in)KV プール 2 倍・出力スループット +25%、Kimi-K3.1 の DSA + MLA draft + DCP プールを direct linker で対応、Inkling 2 の MoE routing + quantization + grouped GEMM、GLM-4.7-Flash が compressed-tensors W4A16 チェックポイント読込、Quark int4 W4A16 on ROCm、**MXFP8 KV pages を hicache L3 に payload + scales objects として保存**、LiteTopK prefill indexer を DSA(FP8)+ DeepSeek-V4.1(FP4)で opt-in 対応、FP4 Marlin による compressed-tensors split-expert MXFP4 MoE などが入った。T-Head SAIL PPU が MLA + FA3/FlashMLA + MTP/EAGLE + CUDA graphs をサポート。`--moe-runner-backend triton_kernel` は削除。

## 量子化関連の変更点
- 新規対応手法/フォーマット:
  - **compressed-tensors W4A16**:GLM-4.7-Flash がチェックポイント読み込み対応(#49531)、split-expert MXFP4 MoE を FP4 Marlin 経由で serve(#41289)。
  - **Quark int4 W4A16 on ROCm + gfx1151 Strix Halo decode/prefill**(#47695)。
  - **MXFP8**:hicache L3 で KV pages を payload + scales objects として保存(#46936)、DSpark 向け MXFP8 draft lm_head を opt-in(`--speculative-dspark-lm-head-dtype`、#49595)、FlashInfer b12x で block-fp8-as-MXFP8 linears on SM12x(DeepSeek-V4.1-Flash で req/s 0.766 → 0.801、#45262)、HALOps を opt-in MXFP8 GEMM backend として追加(Blackwell + mxfp8 megamoe サポート、#47853)。
  - **FP4**:mem_cache で FP4 MLA block scales を KV と一緒に移動(#44437)、LiteTopK prefill indexer を DSA(FP8)+ DeepSeek-V4.1(FP4)で opt-in(GLM-5.3 FP8 8× B300、単発 128K request の TTFT 6690 → 5837 ms、#47469)、[AMD] gfx950 sparse MLA + DCP top-k + FP4 index-K for Kimi-K3.1(#50997)。
  - **NVFP4**:InstantTensor で load-time GPU memory を KV cache に戻す(GLM-5.3 NVFP4 TP4 B200 で KV cache 812k → 836k tokens、#45886)、[AMD] minimax で gfx950 sparse attention + NVFP4 KV + DSpark verify kernels(#46690)、CuTe DSL NVFP4 MoE で SiTU 対応(Kimi-K3 W4A16、#44148)、Qwen3.5-397B NVFP4 MTP on GB300 TP8 で TPS/user p50 706.4 → 752.8(#45474)、Muse Spark Open NVFP4 on GB300 で decode +1.1% (TP4) / +1.4% (TP8) at c=1(#45876)、trtllm_mha + full-attn decode KV を CTA 分割(Muse Spark Open NVFP4 4× GB300、concurrency 48 で 46,373 → 64,231 tok/s、#46082)。
- 既存手法の改善:
  - **Gemma-4 on H200**:KV cache を opt-in で FP8 化、KV トークン数 2 倍 → 出力スループット最大 +25%(#46965)。
  - **FA4 SM90 FP8 e4m3 KV cache for head_dim 256/512**:Gemma-4-31B-it FP8-block で KV pool 405,504 → 811,072 tokens、1k in / 256 out で出力スループット +25%(1× H200)。
  - Qwen3-235B FP8 TP4 on MI325X で低 concurrency の出力スループットが 2 倍超(AITER CK blockscale GEMM が MI300 系でデフォルト化、#43815)。
  - **Speculative**:T-Head SAIL PPU が MLA(FA3/FlashMLA)+ MTP/EAGLE + CUDA graphs サポート(#45946)、DSpark 向け int8 Markov walk fused kernel on Hopper(bs≤64、throughput +1.2%〜+9.0% 6 model pair、#42855)、EAGLE 向け uniform_q_len を target-verify plan に渡す(Qwen3.5-397B FP8 256k agentic で p50 decode +15.0%、#44115)、EAGLE draft KV pool を DCP-widened size に予算化(#39799)、Kimi-K3.1 DSA + MLA draft + DCP pools を direct linker で対応(#49355)。
  - **MoE/paged-experts**:paged-experts で slot lookup を decide に fuse(decode 234.1 tok/s、+10.3%、int4 Qwen3-30B-A3B on 5070 Ti、#46457)、exact pinned host memory(13.9 GiB、25% 削減、#46456)、experts をディスク保持で後続起動の weight load をスキップ(Qwen3-30B-A3B-GPTQ-Int4 で load_model 34 → 21.7 s、#48642)。
  - **kv-cache**:Let platform plugins register KV cache dtypes(#49717)。
- 対応モデル拡張:
  - **Inkling 2**:MoE routing + quantization + grouped GEMM kernels 一式(#50525)、DFLASH draft bf16 GEMMs のチューニング済 dispatch(#45876)。
  - **Kimi-K3.1**:1P2D(KDA kernel per decode 3.31 → 0.84 ms、concurrency 72、#48613)、opt-in persistent MXFP4 decode MoE kernel(#48638)、direct linker で DSA + MLA draft + DCP。
  - **DeepSeek-V4.1-Flash**:MXFP4 decode MoE kernel generalization(#49091)、BF16 prefill indexer score epilogue 融合(#45807)、`--moe-runner-backend auto` でルーティング最適化。
  - **Gemma-4**:Bolt E4B + Gemma4 prefill CUDA graphs 修正(#46663)、per-layer attention backend(#44399)、FA4 SM90 FP8 e4m3 KV head_dim 256/512 対応。
  - **Qwen3.5**:GDN dense vs GPTQ init 判定を checkpoint precision + dynamic exclusion から行う(#39741)。
  - **Hy-Nomas**:INT8 DiT + FP8 VAE(#46964)、INT8 weight dequantization 融合(平均 14.335 → 11.221 s on 4090 D、#49270)。
  - **GPTQ/AWQ MoE Triton kernel**:scale grid validation + logical K for even_Ks(#48556 illegal mem access 修正、#49337 AWQ 検証)。
- Breaking:
  - `--moe-runner-backend triton_kernel` 削除。`auto` で gpt-oss BF16 → triton、gpt-oss MXFP4 on SM90 → flashinfer_mxfp4、SM90 未満 MXFP4 → BF16 に dequant。
  - trtllm-gen MXFP4 MoE workspace を weight load 時に pre-allocate(#51995)。

## 影響範囲
- ユーザ視点の変化:
  - **Gemma-4 FP8 KV cache が公式 opt-in 配布**。KV プール 2 倍・出力 +25% で Hiroya focus の gemma-4 × kv-cache-quant × FP8 の実運用組み合わせが揃う。
  - **compressed-tensors 生態系との統合が進む**(W4A16 + Quark int4 ROCm)。vLLM ↔ sglang の互換性は次節点。
  - MXFP8 が KV cache(hicache L3)まで降りた初の engine。
  - **1.0.0 到達**でバージョニング安定化、本番投入の心理的障壁が下がる。
- API/CLI 変更の有無:
  - BREAKING: `--moe-runner-backend triton_kernel` 削除。
  - 新フラグ:`--speculative-dspark-lm-head-dtype`(MXFP8 draft lm_head)、HALOps(opt-in MXFP8 GEMM backend)。

## 注目度コメント
Hiroya focus(NVFP4 / MXFP4 / gemma-4 / moe-quant / kv-cache-quant)が全て複数ヒット + **1.0.0 ステータス**が加わり、GPTQModel v7.14.0 / TRT-LLM v1.4.0rc5 と合わせて「engine 三連弾」の中核。特に Gemma-4 FP8 KV cache(#46965)は火曜定例で単独議題にできるインパクト。Kimi-K3.1 DSA + MLA direct linker 対応は次世代推論スタックの仕上がりを示唆。
