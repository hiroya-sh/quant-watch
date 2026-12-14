---
id: "2026-W50-021"
type: hf-model
title: "Haru-122B-A10B-Preview GGUF/NVFP4 wave"
url: "https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview-GGUF"
discovered: "2026-12-07"
published: "2026-12-01"
base_model: "Haru-122B-A10B-Preview"
models: []
architectures: [moe]
methods: [NVFP4, GGUF]
tech: [low-bit-fp4, low-bit-4, moe-quant, llamacpp-ready]
priority: normal
sources: [hf-models]
status: new
related: []
---

## 日本語要約
Haru-122B-A10B-Preview(総 122B / active 10B の MoE preview モデル)の GGUF + NVFP4 配布 2 本。**higurashi-ai/Haru-122B-A10B-Preview-GGUF**(DL 34,747 / Likes 21、NVFP4 タグ)が主、sakasegawa 版(DL 15,651 / Likes 1)が後追い。A10B という 10B active サイズで Qwen4-35B-A3B(3B active)より大きな experts budget を取る戦略。

## 量子化仕様
- ベースモデル: Haru-122B-A10B-Preview
- 量子化手法: NVFP4(タグ) + 標準 GGUF Q4/Q6/Q8 系
- ビット幅: 4-bit(NVFP4)〜 8-bit(Q8)
- 量子化対象: weight
- ファイルフォーマット: GGUF(NVFP4 を GGUF ラッパー経由で提供)

## 精度報告(あれば)
- Model card は preview バージョンとしての量子化挙動報告が中心。active 10B サイズは MoE 推論の効率で優位性を示唆。

## ダウンロード/利用状況
- 2 本合計 DL ~50k。preview ステータスの 122B モデルとしては健全。

## 注目度コメント
A10B(active 10B)という中間サイズ MoE の NVFP4 公開は参考事例。Hiroya focus(NVFP4 + moe-quant)に該当。
