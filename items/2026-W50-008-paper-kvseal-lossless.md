---
id: "2026-W50-008"
type: paper
title: "KVSeal: Serving Long-Context LLMs with Losslessly Compressed KV Caches"
url: "https://arxiv.org/abs/2611.40469"
discovered: "2026-12-07"
published: "2026-11-30"
authors: [Hangyu Liang, Zeyu Mi]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, lossless-compression, kv-cache-compression-non-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
量子化や eviction ではなく、**精度を 1 bit も劣化させない lossless 圧縮で resident KV cache を縮める** serving システム KVSeal の提案。従来の lossless 圧縮は静的な重み縮小やワーカ間の KV 転送削減に使われてきたが、resident(メモリ常駐)KV に適用するには「page が埋まる途中で online 圧縮」「圧縮状態を block 単位で管理」「decode パスで即座に伸長」という 3 点が必要で、既存の serving stack はどれも未対応だった。KVSeal はこの 3 点を揃え、長文脈タスク(1 request = 1 repo / 1 collection / 長エージェント trajectory)で精度を完全維持しながら KV メモリを削減。

## 手法
- **Online lossless compression of resident KV**:page が埋まる過程で逐次圧縮(fill と compress をオーバーラップ)。
- **Block-independent management**:圧縮 block を独立に管理し、attention が必要とする K/V だけを伸長。
- **Decode-path 伸長**:decode step で即座に展開するための軽量カーネルを提供。
- 精度は完全保存(every original K/V bit を保持)。

## 評価
- 対象モデル: (abstract 内では具体的モデル未記載、long-context workloads 向けの実験が中心と予想)
- ビット幅: lossless(可変、圧縮率はデータ依存)
- 精度劣化: ゼロ(lossless)
- スループット/メモリ: KV storage 削減率 + long-context accuracy 保持を強調(長文脈で崩れがちな eviction/sparse 系と対比)

## 既存手法との差分
- 既存の lossless 圧縮:静的重み・ワーカ間転送のみ → KVSeal は **常駐 KV** に適用。
- 既存の低ビット量子化(KVQuant / NVFP4 KV):長文脈タスクで accuracy 低下が観測されがち → KVSeal は lossless なのでこの問題を回避。
- Eviction / sparse attention と比べ「何を見るか」を変えない選択。

## 注目度コメント
Hiroya focus **kv-cache-quant** の周辺技術として重要(「量子化しない」という競合アプローチ)。火曜定例で [[items/2026-W50-007-paper-sealkv|SealKV]] と対比するとわかりやすい:同じ「KV cache を縮める」目的で、SealKV は trellis 低ビット量子化 / KVSeal は lossless。長文脈 agentic workloads で精度が崩れるのが怖いケースは KVSeal、速度を優先するケースは SealKV。
