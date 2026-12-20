---
id: "2026-W52-046"
type: paper
title: "Contention-Aware On-Device LLM Inference with Quality-Predicted KV Cache Compression"
url: "https://arxiv.org/abs/2612.27983"
discovered: "2026-12-21"
published: "2026-12-17"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, mixed-precision]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

スマホ / ラップトップ / embedded GPU は LLM 推論を他アプリ (ゲーム / カメラ / CV pipeline) と並行動作、compute/memory/thermal を取り合う。Galaxy S25 で Qwen2.5-1.5B + 商用 3D ゲームを同時実行、ゲーム fps が 90 → 28 FPS に低下、LLM decode latency は 3.5x 増。既存 inference engine (llama.cpp 等) は fixed policy で co-runner を無視。本論文は co-runner 存在下で KV cache compression の quality を予測、必要量だけ圧縮する contention-aware system を提案。

## 手法

- co-runner を OS-level signal (PSI / cgroup / thermal) で検出。
- KV compression 強度を quality predictor で動的調整、必要最小限の精度低下で compute/memory を解放。
- fixed-policy baseline との比較で ゲーム/他アプリ の UX を保持。

## 評価

- デバイス: Galaxy S25
- モデル: Qwen2.5-1.5B
- 精度劣化: quality predictor で LLM 精度下げ幅を最小化

## 注目度コメント

focus tech `kv-cache-quant` の **on-device 版応答**。W52 2612.28330 FaithKV (device-edge 協調) と対で device-side KV 圧縮の 2 軸同時着地。
