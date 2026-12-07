---
id: "2026-W50-018"
type: github
subtype: library
title: "bitsandbytes-foundation/bitsandbytes: continuous-release_main (1.33.7.preview)"
url: "https://github.com/bitsandbytes-foundation/bitsandbytes/releases/tag/continuous-release_main"
discovered: "2026-12-07"
published: "2026-12-03"
repo: "bitsandbytes-foundation/bitsandbytes"
release_tag: "continuous-release_main"
models: []
architectures: [transformer]
methods: [bitsandbytes]
tech: [low-bit-4, low-bit-8, ptq, qat]
priority: normal
sources: [github]
status: new
related: []
---

## 日本語要約
bitsandbytes は main branch の自動 nightly wheel を `continuous-release_main` タグで常時更新する運用。W50 窓内の最新プレビュー wheel 版は **1.33.7.preview**(2026-12-03 更新)で、macOS 14+ arm64 / Linux aarch64 + x86_64 / Windows x86_64 + arm64 の 5 プラットフォームビルド。release body は install 手順の案内のみで、具体的な機能変更 changelog は release note には出さない方針(commit 履歴 or 次の tagged release で差分明記)。

## 量子化関連の変更点
- 新規対応手法/フォーマット: 本 continuous-release では未公開(tagged release 待ち)。
- 既存手法の改善: nightly ビルドの安定化のみ。
- 対応モデル拡張: なし。

## 影響範囲
- ユーザ視点の変化: `--force-reinstall` に `--no-deps` を付けないと custom PyTorch(Intel XPU, ROCm 等)が CUDA 版に置き換わる旨の警告を強調(bitsandbytes の非標準 Torch 対応状況を踏まえた注意喚起)。
- API/CLI 変更の有無: なし。

## 注目度コメント
nightly プレビュー wheel。bitsandbytes は量子化界で歴史的に INT8/NF4 の BAse 位置を占めるが、W50 窓内では機能追加なし。tagged release(前回は 0.49 系列が過去にあった)まで保留。
