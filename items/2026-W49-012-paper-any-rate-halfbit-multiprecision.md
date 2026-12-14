---
id: "2026-W49-012"
type: "paper"
title: "Any-Rate: Half-Bit Multi-Precision LLM Quantization with Coded Bit-Planes"
url: "https://arxiv.org/abs/2611.34402"
discovered: "2026-11-30"
published: "2026-11-25"
authors: [Hoonki Lee, Haechan Shin, Hyuntaek Jung]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [Any-Rate]
tech: [mixed-precision, weight-only, low-bit-2, low-bit-3, low-bit-4]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

1 つの checkpoint から **2.0-8.0 bit の間を 0.5 bit 刻み**で読み出せる **Any-Rate**。block あたり拡張 Hamming codeword を一部 bit-plane に割り当て (0.5 bit/weight)、行ごとに共有 LUT を使って "leading bits だけ読んで下位を無視" する nested 量子化の粒度を 2× に細かく。

## 注目度コメント

on-device deployment の memory/energy budget が可変の時に **同一 ckpt から 0.5-bit 単位で serve** できる。W46/W47 で見た "1 ckpt 多 bit" 系の発展形。実運用で ckpt 配布コストが減る方向。
