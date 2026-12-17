# BMR Precision

<img src="icon.png" alt="BMR Precision" width="96" height="96">

**0.4.1.0 · Hoshi · Dalamud API 15 · AGPL-3.0-or-later**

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

If upgrading from 0.4.0.92 or earlier, restart the game once.

Add the URL above to Dalamud's custom plugin repositories, enable it and save. Install **BMR Precision** and use `/bmrprecision` to configure movement, target distance and dodge timing. Movement control requires Automovement in BossMod Reborn.

## 0.4.1.0
重大な障害以外のログ出力を停止し、旧版の自動生成ログを整理します。手動の記録は保持します。
Only critical errors are logged. Legacy automatic traces are removed; manual recordings are retained.

[Releases](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.1) · [本体 / Plugin](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.1/BmrPrecision-0.4.1.zip) · [ソース / Source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.1/BmrPrecision-0.4.1-source.zip)

新規導入時は設定画面の8項目をすべてONにします。判定マージン0.40秒、予備退避の加算0.00秒、希望距離−24.00m、許容幅±25.00m、退避用移動技優先です。保存済みの設定は変更しません。第三者ライブラリの条件は同梱の `THIRD-PARTY-NOTICES.txt` を参照してください。

New installations enable all eight options with a 0.40 s safety margin, 0.00 s extra retreat time, a target distance of −24.00 m ±25.00 m and priority for escape skills. Saved settings are unchanged. Third-party terms are included in `THIRD-PARTY-NOTICES.txt`.
