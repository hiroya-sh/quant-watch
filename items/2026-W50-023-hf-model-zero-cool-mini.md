---
id: "2026-W50-023"
type: hf-model
title: "Zero-Cool-Mini GGUF + EXL3 wave"
url: "https://huggingface.co/freakyskittle/Zero-Cool-Mini-GGUF"
discovered: "2026-12-07"
published: "2026-11-30"
base_model: "Zero-Cool-Mini"
models: []
architectures: [transformer]
methods: [NVFP4, GGUF, EXL3]
tech: [low-bit-fp4, low-bit-4, llamacpp-ready]
priority: normal
sources: [hf-models]
status: new
related: []
---

## 日本語要約
Zero-Cool-Mini(小型モデル、独立系)の NVFP4 + GGUF と EXL3 配布 4 本。freakyskittle/Zero-Cool-Mini-GGUF(DL 26,165 / Likes 10、NVFP4 タグ)が主、grant-ai / Cambriyn の EXL3、mradermacher の GGUF が後追い。EXL3 を含めた配布は exllamav3 エコシステムが引き続き活発。

## 量子化仕様
- ベースモデル: Zero-Cool-Mini
- 量子化手法: GGUF + NVFP4、EXL3
- ビット幅: 4-bit(NVFP4 GGUF / EXL3)
- 量子化対象: weight
- ファイルフォーマット: GGUF, EXL3

## 精度報告(あれば)
- Model card は minimal。freakyskittle は週内の wave model として先行。

## ダウンロード/利用状況
- 4 本合計 DL ~26k(freakyskittle 単独で大半)。

## 注目度コメント
Hiroya focus(NVFP4)に該当する小型モデル派生の 1 本。火曜定例対象外だが、NVFP4 の community adoption 計測に有用。
