# StepFit

FFXIVで足元の形に合わせて両足の位置と角度を調整し、腰と上体でバランスを取ります。補正は自分のキャラクターの見た目にのみ適用され、ゲーム内の移動座標は変わりません。

StepFit adjusts your character’s feet to match the surfaces beneath them and shifts the hips and torso for balance. These changes affect only how your character looks on your screen. Your position in the game stays the same.

## 導入と更新 / Installation and updates

**Dalamud カスタムリポジトリ / Custom plugin repository**

```text
https://raw.githubusercontent.com/Hoshi717536/Tools/main/repo.json
```

1. Dalamudの設定で上記URLをカスタムプラグインリポジトリに追加し、有効にして保存します。
2. プラグインインストーラーで **StepFit** を検索してインストールします。更新も同じ画面から行えます。

1. In Dalamud settings, add the URL above to **Custom Plugin Repositories**, enable it and save.
2. Search for **StepFit** in the plugin installer. Use the same installer for updates.

## テスト版 / Testing

通常版とテスト版は上記の同じURLで配布します。テスト版を希望する場合は、Dalamudのテスト版受信を有効にし、インストール済みのStepFitを右クリックして **Receive plugin testing versions** をオンにしてください。項目が灰色の場合は、先に通常版を0.8.18.1以降に更新してください。

Both channels use the same URL. To try previews, enable plugin testing in Dalamud, then right-click StepFit under installed plugins and select **Receive plugin testing versions**. If the option is disabled, first update to stable 0.8.18.1 or later.

## 操作 / Commands

| コマンド / Command | 操作 | Action |
| --- | --- | --- |
| `/stepfit` | 設定画面を開く・閉じる | Toggle settings |
| `/stepfit on` | 補正を有効にする | Enable adjustment |
| `/stepfit off` | 補正を停止する | Disable adjustment |

FFXIVクライアントの言語が日本語なら日本語、それ以外なら英語で表示します。

StepFit uses Japanese when the FFXIV client runs in Japanese and English for all other client languages.

## 0.8.21 の変更点 / Changes in 0.8.21

Simple Heelsとの自動連携を追加しました。靴の高さはSimple Heelsに任せ、StepFitは地形に合わせて姿勢を補正します。追加設定は不要です。連携時は設定画面に靴の補正値を表示します。

Added automatic Simple Heels integration. Simple Heels controls footwear height while StepFit adjusts the pose to the terrain. No setup is required. The settings window shows the reported shoe offset when linked.

Simple Heelsは任意です。靴の高さをStepFitの「靴底の微調整」にも設定している場合は、重複分を取り除いてください。足場データの `shoeMm` はSimple Heelsが通知した靴の設定値、`externalMm` は連携中の描画位置の高さ、`bodyMm` はStepFitの地形補正です。一時的な上書きや装備変更の直後は、設定値と描画位置が異なる場合があります。

Simple Heels is optional. If you previously compensated for the same footwear manually in StepFit, remove the duplicate trim. In the terrain report, `shoeMm` is the configured footwear height, `externalMm` is the observed draw offset while linked and `bodyMm` is the terrain correction. Temporary overrides and equipment transitions can produce different configured and rendered offsets.

## 0.8.20.1 の変更点 / Changes in 0.8.20.1

Dalamudの更新情報に0.8.20の変更履歴を追加し、GitHubのリリース説明にも反映しました。補正動作と設定は0.8.20と同じです。

Restored the 0.8.20 changelog in the Dalamud update information and GitHub release notes. Foot placement and settings are unchanged.

## 0.8.20 の変更点 / Changes in 0.8.20

- 左右に傾いた斜面では、つま先の向きと足首の角度を調整し、必要に応じて足幅を狭めます。
- 段差で上下に片足ずつ置いて安定できる場合は、その姿勢を優先します。静止中に足首が測定位置からずれて、靴が浮いたり沈んだりする問題を修正しました。
- 「歩行時も補正」の下に「コンテンツ中も有効」を追加しました。初期値はオフです。オンでも戦闘中やカットシーン中は一時停止します。
- 0.8.19.1 テスト版の接地判定と丸い足場の調整も含みます。

- On cross-slopes, StepFit adjusts toe direction and ankle angles and narrows the stance when needed.
- At a step, StepFit prefers a stable stance with one foot on each level. Fixed a mismatch between sampled and animated ankle positions that could leave shoes floating or sunk into the ground.
- **Enable in duties** appears below **Adjust while walking** and defaults to off. Combat and cutscenes still pause adjustment.
- Includes the contact and rounded-surface changes from the 0.8.19.1 preview.

## 0.8.19.1 テスト版の変更点 / Changes in 0.8.19.1 testing

静止時、両足の衝突面より下に表示モデルがある場合は、靴底を支えられるか、両脚を下ろす空間があるかを確認します。丸い足場では頂点付近に両足を前後に置く姿勢を優先し、同じ足場の急斜面側だけに体重が偏る姿勢を避けます。設定の追加はありません。

While standing still, StepFit checks the visible surface below a pair of collision contacts for sole support and clearance. On rounded surfaces it tries a staggered stance near the crest first and avoids relying on a steep flank while the other foot barely touches the top. No new settings are required.

## 0.8.18.1 の変更点 / Changes in 0.8.18.1

配布一覧とインストール済みプラグインのリポジトリURLを統一し、テスト版の受信設定に対応しました。接地処理は0.8.18と同じです。

The installed manifest now matches the repository URL in the catalog so that the testing option is available. Foot placement is unchanged from 0.8.18.

## 0.8.18 の変更点 / Changes in 0.8.18

プラグインの更新や再有効化後に、アニメーション更新の確認で補正が停止する問題を修正しました。

初回は足元の補正が有効で、左右の足場を示す線と記号は非表示です。確認したい場合は `/stepfit` で「足場を表示」をオンにしてください。更新時は保存済みの表示設定を引き継ぎます。

設定画面で家具・庭具の再測定中にメッセージが点滅し、操作項目が上下する問題を修正しました。「接地の状態」は常に表示され、枠内をスクロールして測定値を確認できます。

This update fixes a check that could stop adjustments after updating or re-enabling StepFit.

On first installation, foot placement is active and the ground markers are hidden. To see the markers, enable **Show footholds (L / R)** in `/stepfit`. Updates preserve your saved preference.

Rescanning furnishings no longer flashes a warning or moves the controls. **Ground contact** stays visible in a fixed-height panel. Scroll inside the panel to see more measurements.

## 足場の測定 / Surface detection

補正中は地形・家具・庭具のモデルを直接測定し、ゲーム内の衝突判定を併用します。旧版で直接測定をオフにしていた場合も同じ動作になります。画面深度の読み取りは行いません。

When adjustment is on, StepFit samples terrain and furnishing models directly and checks in-game collisions. This also applies to installations that previously disabled direct sampling. StepFit no longer reads screen depth.

## 補正の範囲 / Limitations

ゲームが読み込んだ地形や家具の形状と実際に見える面に差がある場合、足が浮いたり埋まったりすることがあります。負荷や表示に問題がある場合は `/stepfit off` で停止できます。

Your feet may float or clip if the loaded terrain or furnishing geometry differs from the visible surface. Use `/stepfit off` to stop adjustments if you notice visual or performance issues.

## 配布ファイル / Downloads

[GitHub Releases](https://github.com/Hoshi717536/Tools/releases) からインストール用ZIP、ソースとテストを含む別配布の `-source.zip`、更新用JSON、SHA-256一覧を取得できます。

Each release includes a plugin ZIP, a separate `-source.zip` with build instructions and tests, the Dalamud feed and SHA-256 checksums.

## ライセンス / License

AGPL-3.0-or-later。著作権表示と変更履歴は各ZIPの `NOTICE.md`、ライセンス全文は `LICENSE.txt` をご覧ください。

See `NOTICE.md` for copyright notices and changes, and `LICENSE.txt` for the full AGPL-3.0-or-later license.
