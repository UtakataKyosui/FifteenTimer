#!/bin/bash
# PyInstallerを使用してシングルバイナリを作成するスクリプト

echo "🔨 15分タイマーのバイナリをビルド中..."

# 古いビルドを削除
rm -rf build dist *.spec

# 本番版（15分）のビルド
echo "📦 本番版（fifteen_timer）をビルド中..."
./venv/bin/pyinstaller \
    --onefile \
    --name fifteen_timer \
    --clean \
    --console \
    fifteen_timer.py

# テスト版（10秒）のビルド
echo "📦 テスト版（test_timer）をビルド中..."
./venv/bin/pyinstaller \
    --onefile \
    --name test_timer \
    --clean \
    --console \
    test_timer.py

echo ""
echo "✅ ビルド完了！"
echo ""
echo "バイナリファイルの場所:"
echo "  本番版: ./dist/fifteen_timer"
echo "  テスト版: ./dist/test_timer"
echo ""
echo "実行方法:"
echo "  ./dist/test_timer"
echo "  ./dist/fifteen_timer"
echo ""
echo "注意: これらのバイナリはこのLinux環境専用です。"
echo "他のプラットフォームでは再ビルドが必要です。"
