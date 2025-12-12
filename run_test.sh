#!/bin/bash
# 15分タイマー起動スクリプト（テスト版：10秒）

# 仮想環境が存在しない場合はセットアップを促す
if [ ! -d "venv" ]; then
    echo "❌ 仮想環境が見つかりません。"
    echo "まず setup.sh を実行してください:"
    echo "  chmod +x setup.sh"
    echo "  ./setup.sh"
    exit 1
fi

# テスト版タイマーを起動
./venv/bin/python3 test_timer.py
