#!/bin/bash
# 15分タイマーのセットアップスクリプト

echo "🔧 15分タイマーのセットアップを開始します..."

# 仮想環境の作成
echo "📦 仮想環境を作成中..."
python3 -m venv venv

# 仮想環境の有効化とパッケージのインストール
echo "📥 依存パッケージをインストール中..."
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

echo "✅ セットアップ完了！"
echo ""
echo "使い方:"
echo "  テスト版（10秒）: ./venv/bin/python3 test_timer.py"
echo "  本番版（15分）  : ./venv/bin/python3 fifteen_timer.py"
echo ""
echo "または起動スクリプトを使用:"
echo "  テスト版: ./run_test.sh"
echo "  本番版  : ./run.sh"
