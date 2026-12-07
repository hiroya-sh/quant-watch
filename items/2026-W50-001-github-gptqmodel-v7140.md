---
id: "2026-W50-001"
type: github
subtype: library
title: "ModelCloud/GPTQModel: v7.14.0"
url: "https://github.com/ModelCloud/GPTQModel/releases/tag/v7.14.0"
discovered: "2026-12-07"
published: "2026-12-02"
repo: "ModelCloud/GPTQModel"
release_tag: "v7.14.0"
models: [google/gemma-4, meta-llama/Llama-3.2, Qwen/Qwen2.5]
architectures: [transformer, moe]
methods: [GPTQ, AWQ, NVFP4, MXFP4, TurboQuant, AutoRound, SmoothQuant, EXL3, GGUF]
tech: [weight-only, kv-cache-quant, calibration-free, mixed-precision, low-bit-2, low-bit-3, low-bit-4, moe-quant, llamacpp-ready]
priority: high
sources: [github]
status: new
related: []
---

## 日本語要約
GPTQModel 7.14.0 は 2026 年最大規模の単発リリース。SINQ(calibration-free)、TWLA(三値重み + 低ビット活性)、Tetra(2-bit Leech-lattice ブロック)、NVFP4(Schur Replay)、OSTQuant W4A16、JointQ、ADMM-Q、MoEQuant(EBSS/AGQ 校正)、G2PTQ、LeapQuant(再帰状態量子化)、CPTC(trellis + YAQA)を一気に追加。**TurboQuant を softmax attention の runtime KV-cache 量子化として実装**(チェックポイント改変なしでロード時に有効化)、新しい `package()` API で量子化済みチェックポイントを llama.cpp `.gguf` へバイト一致で変換する `GGUFPackageConfig` を導入。Humming CUDA GEMM、QQQ W4A8 の BF16 epilogue、ROCm 向け AWQ GEMV_FAST 高速化、FNUZ FP8 ロードなど runtime 側も大幅更新。

## 量子化関連の変更点
- 新規対応手法/フォーマット:
  - **SINQ / A-SINQ**(`SINQConfig(awq=True)` で A-SINQ 校正)。NF4/NF3 コードブック、2D タイリングも opt-in。calibration-free 系の目玉。
  - **TWLA**(ternary weights + optional low-bit activations)
  - **Tetra**(2-bit Leech-lattice blocks)— 近似 2-bit の新規格
  - **NVFP4 weight-only + Schur Replay**(block scale を正規化座標で最小二乗解く、Triton activation scales を replay 座標でランク付け)
  - **OSTQuant W4A16 変換ステージ**(#6487)
  - **JointQ / ADMM-Q / G2PTQ / LeapQuant / CPTC**(trellis coding + two-sided YAQA)
  - **MoEQuant(EBSS/AGQ 校正)**:MoE モデル向けの 2 本立て expert 校正。EBSS beam search、AGQ round-trip 双方テスト済。
  - **TurboQuant runtime softmax-attn KV-cache 量子化**:#6603(feat) + #6612(generation / packed KV 状態保全)+ #6616(peak memory 記述訂正)+ #6649(attention-bias モデル向け per-channel key mean フリーズ)。**チェックポイント不変**で有効化可能な新 runtime 機能。
- 既存手法の改善:
  - `CalibrationConfig.exclude_attention_sinks = None` がデフォルトに。Llama-3 系は GPTQ/QQQ で BOS attention sink を除外して校正 → Llama-3.2-1B のデフォルト QQQ で perplexity 135 → 10.9(使用不能から実用レベルへ)。
  - `CalibrationConfig(spill_path=...)` で層ごとの校正アクティベーションをディスクに退避可能(全手法対応)、RAM/VRAM 節約。
  - サブセット粒度でのレジューム+パック済テンソルスキーマ検証、GPTQ/AWQ 再開でビット一致のチェックポイント再現。
  - `model.save(split_by="layer")` 復活(1 デコーダ層 1 ディレクトリ、ただし SGLang は未対応)。
  - Humming CUDA GEMM、QQQ W4A8 BF16 epilogue、ROCm AWQ GEMV_FAST の dequant 高速化、FNUZ FP8 ロード、EXL3 の FP16/BF16 input-range ガードを GEMM に融合。
- 対応モデル拡張:
  - **Gemma4 系**:audio tower バッファ修復 + processor_config を量子化チェックポイントに保持(#6278)、unused full-length KV-store hook 復元 + transformers 5.23 ドリフト吸収(#6282)、gemma3n/gemma4 の hand edit を vendor patch として記録(#6526)。
  - LFM3 テスト、qwen2_vl GPTQ チェックポイント source layout 保存(dense vision tower 除外)。
- 新 `package()` API:
  - `gptqmodel.package(PackageConfig)` で量子化済みチェックポイントを単一ファイル runtime コンテナへ変換(`export` の長期代替)。初期ターゲット `GGUFPackageConfig` は llama.cpp `.gguf` をバイト一致で書き出し、再量子化なし。

## 影響範囲
- ユーザ視点の変化:
  - **TurboQuant が engine 側で完全に実装された初の公式配布**。チェックポイント改変なし → 既存 GPTQ/AWQ モデルにそのまま載せられる。Hiroya focus(TurboQuant / NVFP4 / kv-cache-quant)が全て 1 リリースにクラスタ。
  - MoE モデルの量子化が EBSS/AGQ で安定(Hiroya focus: moe-quant)。
  - SINQ が calibration-free として配布ラインに入った意義大(校正データ不要の NF4 系)。
- API/CLI 変更の有無:
  - 新規 `gptqmodel` CLI(`doctor` 環境チェック、drift 計測)追加。
  - `package()` API 追加(既存 `save/pack` は維持)。
  - `sccache` 使用時は 0.18.0 以上必須(CUDA 13.3+ ビルド互換性)。

## 注目度コメント
Hiroya focus の **TurboQuant / NVFP4 / moe-quant / kv-cache-quant / gemma-4** が 1 リリースで全部ヒット。火曜定例の筆頭議題。TurboQuant runtime KV 量子化は論文(2605.*)から約半年で公式配布に到達、SINQ/Tetra/CPTC など calibration-free + 2-bit の新しい手法群も同梱で、「vLLM/SGLang が compressed-tensors 経由でこれらをどこまで読めるか」が次の論点。
