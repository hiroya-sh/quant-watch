---
id: "2026-W49-045"
type: "hf-model"
title: "baidu/ERNIE-5.5-Flash-Preview 量子化ウェーブ"
url: "https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview"
discovered: "2026-11-30"
published: "2026-11-25"
base_model: "baidu/ERNIE-5.5-Flash-Preview"
models: []
architectures: [transformer]
methods: []
tech: [weight-only]
priority: "normal"
sources: [hf-models]
status: "new"
related: []
---

## 日本語要約

**baidu が ERNIE-5.5-Flash-Preview を公開** (本週、公式 DL 4,711)。同日中にコミュニティ派生 (**florian862-art/ERNIE-5.5-Flash-Preview-Basalt** が DL **52,145** と最大、その他 ~10 派生) が発生。量子化 scheme は現時点で明示的な NVFP4/MXFP4/GGUF タグ付けが薄いので、まず「新規モデル wave」として記録。

## 量子化仕様

- ベースモデル: baidu/ERNIE-5.5-Flash-Preview (official)
- 派生: florian862-art/ERNIE-5.5-Flash-Preview-Basalt (52,145 DL)、Jundot/ERNIE-5.5-Flash-Preview-oQ2h-mtp (312 DL)、他
- 配布 format: モデル card を精査要 (W50 以降で量子化 format を追跡)

## 注目度コメント

baidu 系の新 base model 投入は久しぶり。taxonomy models に未登録なので新規タグ候補として記録。
