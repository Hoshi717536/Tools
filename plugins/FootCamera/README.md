# Foot Camera

三人称視点でカメラを回しても、足元が画面内の同じ位置に収まるようにします。騎乗中はマウントの足元が基準です。キャラクターごとの身長設定は不要です。

Orbit the third-person camera around your character’s feet, or the base of your mount. No per-character height settings are needed.

## 導入 / Installation

1. Dalamud のカスタムプラグインリポジトリに次の URL を追加し、有効にして保存します。  
   Add this URL to Custom Plugin Repositories in Dalamud, enable it and save.

   ```text
   https://raw.githubusercontent.com/Hoshi717536/Tools/main/repo.json
   ```

2. プラグインインストーラーから **Foot Camera** をインストールします。開発版をお使いの場合は、先に開発版を無効にしてください。  
   Disable any development copy first, then install **Foot Camera** in the plugin installer.

3. `/footcamera` で足元固定のオン・オフを切り替えます。  
   Open `/footcamera` to turn foot anchoring on or off.

## 設定 / Settings

`/footcamera` で設定画面を開きます。以下のオプションの初期値はすべてオフです。  
Open `/footcamera` to configure these options. All optional features below default to off.

- **コンテンツ中のみ有効**：オンにするとID・討滅戦などへの参加中だけ足元固定が有効になります。コンテンツ内では戦闘前や移動中も有効です。オフでは通常フィールドでも動作します。  
  **Duties only:** Restrict anchoring to duties, including travel between encounters. Leave off to enable it in the open world as well.
- **足元（回転中心）にドットを表示**：補正中の足元を示します。騎乗中はマウントの足元です。色と不透明度（RGBA）、半径（1～32 px、初期値3 px）を調整できます。設定画面を閉じても表示されます。  
  **Pivot dot:** Mark the character or mount origin while anchoring is active, even with settings closed. Adjust color and opacity (RGBA) and radius (1–32 px, default 3 px).

- **カメラの注視角度設定（チルトカメラ）をオーバーライドする**：足元固定のON／OFFとゲームパッド／マウス操作モードの組み合わせ別に、4本のスライダーで0～100を指定します（初期値は各28）。「コンテンツ中のみ有効」の場合、コンテンツ外は足元固定OFFの行を使います。プラグイン自体は有効にしておいてください。上書きを解除すると、ゲーム側の値を使います。  
  **Override camera tilt:** Set each combination of anchoring on/off and gamepad/mouse mode independently (0–100, initially 28). With duties only enabled, the off row applies outside duties. Keep the plugin loaded for both rows. Turning off the override resumes the game's own tilt.

## 動作 / Behavior

ゲーム側が決めたカメラの距離を使い、視点と注視点を一緒に動かします。補正で地形に入り込む場合は、手前で止めるため足元が画面上でずれることがあります。極端な上下角や近距離で向きが不安定になる場合は標準の視点を優先します。地形データと見た目が異なる場所では表示が埋まる可能性があります。

The camera and its look point move together, preserving the game's camera distance. Terrain limits can shift the on-screen anchor. Near a vertical singularity or an invalid view, the original camera takes priority. Collision geometry can differ from visible surfaces.

Cammy は任意です。グループポーズ、カットシーン、Cammy の FreeCam・観戦中は補正を休止します。  
Cammy is optional. Correction pauses in GPose, cutscenes and Cammy free camera or spectate modes.

## 0.1.2.0

操作モードと足元固定の状態に連動するチルト設定を追加しました。ゲーム側の保存設定は変更しません。  
Added four tilt profiles without writing to saved game settings.

## 0.1.1.0

コンテンツ限定と回転中心のドットを追加しました。従来の有効・無効設定は維持されます。  
Added duty-only mode and a configurable pivot dot. Your existing enable setting is preserved.

## 0.1.0.9

0.1.0.2 をベースに床への潜り込みと上下反転の対策のみを追加しました。段差の平滑化やジャンプ専用の補正は含みません。公開前の検証はオフラインです。  
Based on 0.1.0.2, with terrain penetration and view inversion guards only. No step smoothing or jump-specific adjustments. Tested offline.

[Releases](https://github.com/Hoshi717536/Tools/releases/tag/FootCamera-v0.1.2) · AGPL-3.0-or-later · Hoshi
