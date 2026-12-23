# BMR Precision

<img src="icon.png" alt="BMR Precision" width="96" height="96">

**0.4.3.1 安定版 / Stable · Hoshi · Dalamud API 15 · AGPL-3.0-or-later**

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

## 0.4.3.1 安定版 / Stable

0.4.4.5 の退避経路と詠唱保護を安定版に反映しました。重大なエラーのみ記録します。

Includes the escape routing and cast protection from 0.4.4.5. Only critical errors are logged.

[Release](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.3.1) · [対応ソース / Corresponding source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.3.1/BmrPrecision-0.4.3.1-source.zip)

## 0.4.2.12 安定版 / Stable

0.4.2.11 の移動判断を安定版に反映しました。複数の予兆と障害物を考慮した退避、射程内への復帰、経路計算の負荷を改善しました。安定版では重大なエラーだけを記録します。

This stable release adopts the movement decisions of 0.4.2.11, improving avoidance, return to attack range and planning cost. Only critical errors are logged.

[Release](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.2.12) · [対応ソース / Corresponding source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.2.12/BmrPrecision-0.4.2.12-source.zip)

## 0.4.2.11 テスト版 / Testing

障害物を回り込む退避で早く離れすぎる問題を修正し、複数の予兆が重なる際の経路計算を軽量化しました。

Avoid premature disengagement on detours and reduce route planning cost for overlapping waves.

## 0.4.2.10 テスト版 / Testing

退避中の方向指定変更による一瞬の停止と、重なる円範囲での折り返し・重複探索を軽減します。

Reduce movement interruptions on positional changes, reversals and repeated searches in overlapping circles.

## 0.4.2.9 テスト版 / Testing

退避前に予兆が変化し、同じ安全余裕で希望距離・方向指定や攻撃射程をより優先できるようになった場合に経路を見直します。

Reconsider preferred combat positions when hazards change before departure, preserving the safety margin.

## 0.4.2.8 テスト版 / Testing

同時着弾で射程外に出る必要がある場合、射程内で動ける時間と復帰に要する時間を比較します。判定マージンは変更していません。

For simultaneous impacts requiring an exit, compare time in range on the way out and time to return. The safety margin is unchanged.

## 0.4.2.7 テスト版 / Testing

退避後の待機中も、攻撃の解決や敵の移動で経路が開いたら、残りの攻撃に対する安全余裕を守って射程内への復帰を開始します。

Reconsider waits as attacks resolve or targets move, checking the remaining timeline before resuming combat movement.

## 0.4.2.6 テスト版 / Testing

時間差攻撃が一部解決した時点で、残りの予兆を避けて射程内に戻れるか確認します。徒歩で退避できる場合に、いったん射程外へ飛んで歩いて戻るなどの無駄な移動を抑えます。

Resume a safe return to range between waves. Avoid optional escape dashes that leave range or require backtracking.

## 0.4.2.5 テスト版 / Testing

退避中に停止幅を含めて安全を確保できた場合、希望距離や方向指定を維持できる途中地点で止まり、必要以上に遠くへ移動しないようにしました。

Stop earlier along an escape route when the remaining hazards, stopping distance and combat positioning allow it.

## 0.4.2.4 テスト版 / Testing

範囲外への退避時に時間に余裕のある経路を優先し、再加速に備えて出発します。退避完了後に外周制限だけで待機が続く問題を修正しました。

Prefer timely exits beyond attack range and allow for reacceleration. Permanent boundaries no longer keep completed evasions active.

## 0.4.2.3 テスト版 / Testing

自分対象の直線頭割りで味方の集合に合わせて向きを再評価します。退避後の移動先の揺れと不要な経路探索・待機時の計測負荷を抑えます。

Reassess self-targeted line stacks as allies gather. Reduce approach oscillation, redundant searches and idle tracing.

## 0.4.2.2 テスト版 / Testing

時間差攻撃では、後続の予兆を避けられる場所を最終段から逆算して退避先を選びます。新たな予兆で経路が成立しなくなった場合、緊急移動の再評価待ちを短縮します。

Select escape routes by working backwards from later attacks. Reassess emergency movement sooner when a new warning invalidates the route.

## 0.4.2.1 テスト版 / Testing

移動方法にかかわらず予兆を抜ける期限を共通の基準で判定します。退避中の往復、障害物付近の停止、重複処理を抑えました。

Unified hazard exit deadlines across movement modes and reduced reversals, stalls near obstacles and duplicate checks.

## 0.4.2.0 テスト版 / Testing
戦闘中の接続確認の重複を減らし、予兆がある際の通常接近と退避の二重処理を抑えました。
Reduced repeated connection checks and redundant approach processing during hazard avoidance.

[Releases](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.2-testing) · [本体 / Plugin](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.2-testing/BmrPrecision-0.4.2.zip) · [ソース / Source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.2-testing/BmrPrecision-0.4.2-source.zip)

新規導入時は設定画面の7項目をすべてONにします。判定マージン0.40秒、3次元経路の加算余裕0.00秒、希望距離−24.00m、許容幅±25.00m、退避用移動技優先です。保存済みの設定は変更しません。第三者ライブラリの条件は同梱の `THIRD-PARTY-NOTICES.txt` を参照してください。

New installations enable all seven options with a 0.40 s safety margin, 0.00 s extra retreat time, a target distance of −24.00 m ±25.00 m and priority for escape skills. Saved settings are unchanged. Third-party terms are included in `THIRD-PARTY-NOTICES.txt`.
