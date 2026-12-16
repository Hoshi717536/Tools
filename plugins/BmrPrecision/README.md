# BMR Precision

<img src="icon.png" alt="BMR Precision" width="96" height="96">

**0.4.0.93 · Hoshi · Dalamud API 15 · AGPL-3.0-or-later**

BossMod Reborn の自動移動を調整する、Hoshi 製の独立したプラグインです。Combat Reborn チームの公式製品ではありません。

設定したリポジトリのURLはそのままで更新できます。

## 導入と設定

1. BossMod Reborn を導入します。移動技での接近を使う場合は Rotation Solver Reborn も用意してください。
2. Dalamud のカスタムプラグインリポジトリに下記の URL を追加し、有効にして保存します。
3. プラグインインストーラーで **BMR Precision** を検索してインストールします。
4. `/bmrprecision` で設定を開きます。移動経路の評価、希望距離、退避のタイミングなどを個別に調整できます。移動制御には BossMod Reborn の Automovement を有効にしてください。

```text
https://raw.githubusercontent.com/Hoshi717536/Tools/main/repo.json
```

## Installation

BMR Precision is an independent add-on by Hoshi, not an official Combat Reborn release. Install BossMod Reborn first. Rotation Solver Reborn is needed for the optional gap-closer integration.

Restart the game once after upgrading from an earlier version.

Add the URL above to Dalamud's custom plugin repositories, enable it and save. Install **BMR Precision** and use `/bmrprecision` to configure movement, target distance and dodge timing. Movement control requires Automovement in BossMod Reborn.

## 0.4.0.93

[Releases](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.0.93) · [本体 / Plugin](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.0.93/BmrPrecision-0.4.0.93.zip) · [ソース / Source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.0.93/BmrPrecision-0.4.0.93-source.zip)

Daily Routines の初期化と競合するプロセス全体への接続を廃止しました。旧版からの更新時はゲームを一度再起動してください。設定をスクロールしても閉じるボタンが残り、折り畳み・展開時も右上のボタン位置を維持します。第三者ライブラリの条件は同梱の `THIRD-PARTY-NOTICES.txt` を参照してください。

Removed process-wide JIT interception to avoid a conflict during Daily Routines initialization. Settings now scroll below a fixed header. Folding keeps the controls in place. Third-party terms are included in `THIRD-PARTY-NOTICES.txt`.
