# BMR Precision

<img src="icon.png" alt="BMR Precision" width="96" height="96">

**0.5.0.2 公開版 / Stable · Hoshi · Dalamud API 15 · AGPL-3.0-or-later**

## 0.5.0.2 BMR互換性 / BMR compatibility

BossMod Reborn 7.5.8.40でベクター経路に接続できず、方向指定の距離補正も機能しなくなる問題を修正しました。旧形式との互換性を維持しています。

Restore vector navigation and positional distance adjustment with BossMod Reborn 7.5.8.40 while retaining support for the previous AI interface.

## 0.5.0.1 通行判定の互換性 / Passability compatibility

Dalamud 更新後の自動接近・徒歩経路の接続不良を修正。接続・解除に使う処理を確認し、互換性が確認できない場合は安全のため接続を停止します。
Check the required hook lifecycle independently of unrelated changes to Dalamud. Incompatible backends remain disabled.

BossMod Reborn の自動移動を調整する、Hoshi 製の独立したプラグインです。Combat Reborn チームの公式製品ではありません。

設定したリポジトリのURLはそのままで更新できます。

## 0.5.0.0 コンテンツごとの補正 / Per-duty corrections

公開版は 0.5.0 系、開発・テスト版は 0.5.1 系です。更新の長い空白や通知の滞留が認められた場合、その時刻は警告の判定にも解除の集計にも使用しません。

「コンテンツごとの補正」で検索・個別の有効化・観測のリセットができます。自動収集・ゲーム内範囲優先は初期値 ON。ベクター評価と Automovement が有効なとき、対応する予兆と技データ・効果通知を照合します。集計は設定フォルダーの duty-corrections.json に保存し、外部には送信しません。OFF やリセットは安全な戦闘外で行ってください。

- 時刻要確認は独立した5回の予測誤差が連続して±50ms以内になった場合に自動解除。多段の同時通知はまとめ、範囲矛盾の記録は解除しません。
- 固定直線は技の幅を変えず、同じ技・範囲定義・詠唱方向で記録した効果方向も回避対象に含めます。
- アグライアショットは既知の定義と一致した場合だけ、往路は幅4m・長さ20m、復路は幅4m・長さ40m。危険域の補正は移動判断用で、BMR本体の描画は変更しません。
- 外周床は円形の縮小と予兆の一致を確認して移動用の境界を安全円全体に置き換えます。別の予兆・障害物・物理的な通行制限は維持し、独自の障害物マップや投影層を移動させません。
- BMRの先行予測の時刻を維持し、技IDを特定できればゲームデータを使います。実詠唱通知後は対応する起点・方向・技定義を優先。本人の被弾や静止した非被弾を適用条件としません。
- 固定の円、直線、扇形、十字、ドーナツ、突進のうち寸法と対応が特定できる場合が対象。特殊処理や情報不足時は警告を維持します。ゲーム内定義は実際の被弾範囲を保証しません。
- 階層の指定がない通常の範囲を照合し、固定円の先行予測を対応する実詠唱で更新します。距離減衰、頭割り、遮蔽等は専用処理を維持し、被弾を認識済みとして記録します。
- 範囲外被弾時は両範囲の和集合を使い、時刻の矛盾とは別に記録します。対応する予兆を特定できない被弾は未認識候補として記録し、回避対象に自動追加しません。
- 公開版は重大なエラーのみを記録し、試験用の独立診断ログは出力しません。0.4秒の標準判定マージンは変えていません。

The stable build stores local correction data without detailed diagnostic logs. Search by duty or action, inspect evidence and disable individual rules. Unmatched attacks are candidates only. Navigation changes do not change BMR overlays.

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

## 0.4.4.7 テスト版 / Testing

詠唱中の微小移動と安全圏からの折り返しを抑え、即時詠唱効果の終了時に発行判定を更新します。

[Release](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.4.7-testing) · [対応ソース / Corresponding source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.4.7-testing/BmrPrecision-0.4.4.7-source.zip)

## 0.4.4.2 テスト版 / Testing

直進できない場合の再接近、退避時の移動指示の引き継ぎと緊急探索の負荷を改善しました。

Recover blocked approaches, preserve escape deadlines on handoff and avoid redundant emergency searches.

## 0.4.4.1 テスト版 / Testing

移動制限と重なる散開の待機、退避終端の再進入、初回の経路処理負荷を改善しました。

## 0.4.4.0 テスト版 / Testing

0.4.4.1 を試験版系列に移行しました。移動判断に変更はなく、検証用の詳細記録を維持します。

Testing channel of 0.4.4.1. Movement is unchanged. Detailed diagnostic logging is retained.

[Release](https://github.com/Hoshi717536/Tools/releases/tag/BmrPrecision-v0.4.4-testing) · [対応ソース / Corresponding source](https://github.com/Hoshi717536/Tools/releases/download/BmrPrecision-v0.4.4-testing/BmrPrecision-0.4.4-source.zip)

## 0.4.4.1 テスト版 / Testing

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
