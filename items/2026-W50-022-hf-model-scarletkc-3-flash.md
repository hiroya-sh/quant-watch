---
id: "2026-W50-022"
type: hf-model
title: "ScarletKc/ScarletKc-3.0-Flash quant trio (GGUF + FP8 + EXL3)"
url: "https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF"
discovered: "2026-12-07"
published: "2026-12-01"
base_model: "ScarletKc-3.0-Flash"
models: []
architectures: [transformer]
methods: [GGUF, EXL3]
tech: [low-bit-fp8, low-bit-4, low-bit-3, llamacpp-ready]
priority: normal
sources: [hf-models]
status: new
related: []
---

## 日本語要約
ScarletKc-3.0-Flash(Flash 系列、独立系統)の 3 形式配布:**GGUF**(DL 15,058 / Likes 18)、**FP8**(cyjin-yl 版、Likes 2)、**EXL3-3.41bpw-hq**(Lazm0 版)。FP8 と GGUF と EXL3 が同週に揃った点が特徴で、「本家 Flash 系列の量子化ルーチン」が小規模モデル派生にも波及している。

## 量子化仕様
- ベースモデル: ScarletKc-3.0-Flash
- 量子化手法: GGUF(Q4/Q5/Q6/Q8)、FP8、EXL3 3.41bpw-hq
- ビット幅: 3.41 bit(EXL3) / 4-6 bit(GGUF) / FP8
- 量子化対象: weight
- ファイルフォーマット: GGUF, safetensors(FP8), EXL3

## 精度報告(あれば)
- EXL3 3.41bpw-hq は精度維持を主張する quant(exllamav3 系列)。model card での具体数値は限定的。

## ダウンロード/利用状況
- GGUF 15k DL、FP8/EXL3 は初動。

## 注目度コメント
small-mid 規模モデルで FP8 + GGUF + EXL3 が揃うのは 2026-11 から目立つ傾向で、HF 量子化配布が「複数 engine 対応」を前提化している流れを示す。Hiroya 監視対象外のモデル系列だが、配布パターンとして記録しておく価値あり。
