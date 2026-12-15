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

## 動作 / Behavior

ゲーム側が決めたカメラの距離を使い、視点と注視点を一緒に動かします。補正で地形に入り込む場合は、手前で止めるため足元が画面上でずれることがあります。極端な上下角や近距離で向きが不安定になる場合は標準の視点を優先します。地形データと見た目が異なる場所では表示が埋まる可能性があります。

The camera and its look point move together, preserving the game's camera distance. Terrain limits can shift the on-screen anchor. Near a vertical singularity or an invalid view, the original camera takes priority. Collision geometry can differ from visible surfaces.

Cammy は任意です。グループポーズ、カットシーン、Cammy の FreeCam・観戦中は補正を休止します。  
Cammy is optional. Correction pauses in GPose, cutscenes and Cammy free camera or spectate modes.

## 0.1.0.9

0.1.0.2 をベースに床への潜り込みと上下反転の対策のみを追加しました。段差の平滑化やジャンプ専用の補正は含みません。公開前の検証はオフラインです。  
Based on 0.1.0.2, with terrain penetration and view inversion guards only. No step smoothing or jump-specific adjustments. Tested offline.

[Releases](https://github.com/Hoshi717536/Tools/releases/tag/FootCamera-v0.1.0.9) · AGPL-3.0-or-later · Hoshi
