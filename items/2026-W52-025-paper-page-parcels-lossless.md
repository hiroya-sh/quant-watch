---
id: "2026-W52-025"
type: paper
title: "Page Parcels: Reducing Memory Storage and Traffic Requirements for Lossless LLM Inference"
url: "https://arxiv.org/abs/2612.21497"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [lossless-compression, low-bit-fp8, kv-cache-compression-non-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

LLM 推論は model weight と KV cache でメモリ容量・帯域の双方に高需要。Page Parcels は model weight と KV cache を **compact bit-exact 形式**で格納、計算前に native FP8 / BF16 に復元する memory-system organization。fixed-width exponent code + outlier stream + 未変更の sign/mantissa field で lossless codec を構成、architecturally には "独立 decode 可能な variable-size chunk" + chunk-vector indexing + parcels packing を実装。

## 手法

- **Codec**: FP8/BF16 の exponent field を fixed-width で再符号化、outlier を別 stream に逃がす。sign + mantissa は無変更 → bit-exact 復元保証。
- **Organization**: independent decodable chunk (variable size) + chunk vector indexing + 複数 parcels の packing で DMA ごとの decode を kernel 実行と重ね合わせ。
- 結果: weight / KV cache の footprint を lossless で削減、HBM 帯域も削減。

## 評価

- 対象モデル: standard LLM (本文参照)
- ビット幅: FP8 / BF16 で lossless (bit-exact)
- スループット/メモリ: lossless で memory footprint 削減 + HBM traffic 削減

## 既存手法との差分

- 既存: FP8/BF16 の直接格納 (no compression) か、lossy quantization (FP4/INT4) で容量削減。
- Page Parcels: **lossless で容量削減**、exponent field に偏った情報分布を悪用。

## 注目度コメント

**強推し**。focus tech 隣接の `lossless-compression`。W52 2612.22688 Coda (speculative-decoding + hierarchical KV) と並ぶ lossless 枠。vLLM / TRT-LLM の FP8 weight serving に prepend 可能な memory-system layer、engine integration の可能性。TRT-LLM rc7 (W52-001) の Mooncake cold-page codec (lossy TurboQuant) との対比で、lossless/lossy 両翼の week。
