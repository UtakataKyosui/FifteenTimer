# 15分タイマー (FifteenTimer)

15分ごとに通知音とシステム通知を出し続けるクロスプラットフォーム対応のタイマープログラムです。

## 特徴

- ⏱️ **15分間隔のタイマー**: 15分ごとに自動的に通知
- 🖥️ **TUI表示**: リアルタイムでカウントダウンとプログレスバーを表示
- 🔔 **システム通知**: デスクトップ通知で15分経過をお知らせ
- 🔊 **通知音**: 音でタイマー終了を通知
- ♾️ **継続動作**: 停止するまで自動的にサイクルを繰り返す
- 🌍 **クロスプラットフォーム**: Windows、macOS、Linuxで動作

## インストール

> [!IMPORTANT]
> Python 3.12以降では、システムのPython環境を保護するため仮想環境（venv）の使用が必要です。

### 自動セットアップ（推奨）

```bash
# セットアップスクリプトを実行
chmod +x setup.sh
./setup.sh
```

### 手動セットアップ

```bash
# 仮想環境を作成
python3 -m venv venv

# 仮想環境を有効化
source venv/bin/activate  # Linux/macOS
# または
venv\Scripts\activate  # Windows

# 依存パッケージをインストール
pip install -r requirements.txt
```

## 使用方法

### 簡単な方法（起動スクリプト使用）

```bash
# テスト版（10秒間隔）
./run_test.sh

# 本番版（15分間隔）
./run.sh
```

### 直接実行する方法

```bash
# テスト版（10秒間隔）
./venv/bin/python3 test_timer.py

# 本番版（15分間隔）
./venv/bin/python3 fifteen_timer.py
```

### 仮想環境を有効化して実行

```bash
source venv/bin/activate
python3 fifteen_timer.py
deactivate  # 終了後
```

### 停止方法

`Ctrl+C` を押してタイマーを停止します。

## TUI画面の見方

```
┌────────────────────────────────────┐
│      ⏱️  15分タイマー              │
│                                    │
│  残り時間: 14:32                   │
│                                    │
│  ██████████░░░░░░░░░░ 32.5%       │
│                                    │
│  サイクル: 3回目                   │
│  開始時刻: 15:30:00                │
│                                    │
│  Ctrl+C で停止                     │
└────────────────────────────────────┘
```

- **残り時間**: 次の通知までの残り時間（分:秒）
- **プログレスバー**: 現在のサイクルの進捗状況
- **サイクル**: これまでに完了したサイクル数

## プラットフォーム別の注意事項

### Linux
- システム通知には `notify-send` や D-Bus が必要な場合があります
- 音声再生には ALSA や PulseAudio が必要です

### macOS
- システム通知は標準で動作します
- 音声再生も標準で動作します

### Windows
- システム通知は Windows 10 以降で動作します
- 音声再生は標準のサウンドデバイスを使用します

## トラブルシューティング

### 通知が表示されない
- Linux: `sudo apt install libnotify-bin` をインストール
- 通知権限を確認してください

### 音が鳴らない
- `notification.wav` ファイルがあることを確認
- システムの音量設定を確認
- `playsound` が正しくインストールされているか確認

### 依存関係のエラー
```bash
pip install --upgrade rich plyer playsound
```

## ライセンス

MIT License

## 貢献

バグ報告や機能提案は Issue でお願いします。
