# BMR Precision

<img src="icon.png" alt="BMR Precision" width="96" height="96">

**0.4.0.92 · Hoshi · Dalamud API 15 · AGPL-3.0-or-later**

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

Please update from 0.4.0.90 for the complete notices and new icon. No changes to plugin behavior.

Add the URL above to Dalamud's custom plugin repositories, enable it and save. Install **BMR Precision** and use `/bmrprecision` to configure movement, target distance and dodge timing. Movement control requires Automovement in BossMod Reborn.

## 0.4.0.92

[Releases](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.0.92) · [本体 / Plugin](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.0.92/BmrPrecision-0.4.0.92.zip) · [ソース / Source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.0.92/BmrPrecision-0.4.0.92-source.zip)

配布版のソースとビルド手順を公開しました。互換性確認用データをハッシュ形式に変更しています。第三者ライブラリの条件は同梱の `THIRD-PARTY-NOTICES.txt` を参照してください。

Source and build instructions are available in the separate source archive. Compatibility checks use compact fingerprints. Third-party terms are included in `THIRD-PARTY-NOTICES.txt`.
