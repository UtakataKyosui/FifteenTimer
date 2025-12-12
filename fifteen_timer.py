#!/usr/bin/env python3
"""
15分タイマープログラム
15分ごとに通知音とシステム通知を出し続けるタイマーです。
"""

import time
from datetime import datetime, timedelta
from rich.live import Live
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn
from rich.table import Table
from rich.console import Console
from plyer import notification
import os
import sys

# 通知音を再生する関数
def play_notification_sound():
    """システムデフォルトの通知音を再生"""
    import subprocess
    import platform
    
    try:
        system = platform.system()
        if system == "Linux":
            # Linux: システム通知音を再生（canberra-gtk-playまたはpaplay）
            # まずcanberra-gtk-playを試す（推奨）
            try:
                subprocess.run(["canberra-gtk-play", "-i", "message"], 
                             stderr=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL,
                             check=True)
                return
            except (subprocess.CalledProcessError, FileNotFoundError):
                pass
            
            # paplayでシステム音を試す
            try:
                subprocess.run(["paplay", "/usr/share/sounds/freedesktop/stereo/message.oga"],
                             stderr=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL,
                             check=True)
                return
            except (subprocess.CalledProcessError, FileNotFoundError):
                pass
            
            # 最後の手段でビープ音
            subprocess.run(["paplay", "/usr/share/sounds/freedesktop/stereo/bell.oga"],
                         stderr=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL,
                         check=False)
                
        elif system == "Darwin":
            # macOS: システムビープ音
            subprocess.run(["afplay", "/System/Library/Sounds/Glass.aiff"],
                         stderr=subprocess.DEVNULL,
                         check=False)
        elif system == "Windows":
            # Windows: システムビープ音
            subprocess.run(["powershell", "-c", "[Console]::Beep(800, 500)"],
                         stderr=subprocess.DEVNULL,
                         check=False)
    except Exception:
        # 音声再生に失敗しても続行
        pass



# システム通知を表示する関数
def show_notification(count):
    """システム通知を表示"""
    try:
        notification.notify(
            title="⏰ 15分タイマー",
            message=f"15分が経過しました！ ({count}回目)",
            app_name="FifteenTimer",
            timeout=10
        )
    except Exception as e:
        # 通知に失敗しても続行
        pass

# TUI表示を生成する関数
def generate_display(elapsed_seconds, cycle_count, start_time):
    """TUIディスプレイを生成"""
    # 15分 = 900秒
    total_seconds = 900
    remaining_seconds = total_seconds - elapsed_seconds
    
    # 残り時間を分:秒形式に変換
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60
    
    # プログレスバーのパーセンテージ
    progress_percent = (elapsed_seconds / total_seconds) * 100
    
    # テーブルを作成
    table = Table.grid(padding=1)
    table.add_column(justify="center", style="cyan")
    
    # タイトル
    table.add_row("⏱️  15分タイマー")
    table.add_row("")
    
    # 残り時間（大きく表示）
    time_display = f"[bold yellow]{minutes:02d}:{seconds:02d}[/bold yellow]"
    table.add_row(f"残り時間: {time_display}")
    table.add_row("")
    
    # プログレスバー（視覚的な表現）
    bar_width = 30
    filled = int(bar_width * progress_percent / 100)
    bar = "█" * filled + "░" * (bar_width - filled)
    table.add_row(f"[cyan]{bar}[/cyan] {progress_percent:.1f}%")
    table.add_row("")
    
    # サイクル数
    table.add_row(f"サイクル: [green]{cycle_count}[/green]回目")
    
    # 開始時刻
    table.add_row(f"開始時刻: {start_time.strftime('%H:%M:%S')}")
    
    # 停止方法
    table.add_row("")
    table.add_row("[dim]Ctrl+C で停止[/dim]")
    
    # パネルで囲む
    panel = Panel(
        table,
        border_style="bright_blue",
        padding=(1, 2)
    )
    
    return panel

def main():
    """メイン関数"""
    console = Console()
    
    # 通知音ファイルの存在確認
    sound_file = os.path.join(os.path.dirname(__file__), "notification.wav")
    if not os.path.exists(sound_file):
        console.print("[yellow]警告: notification.wav が見つかりません。音声通知は無効です。[/yellow]")
    
    console.print("[green]15分タイマーを開始します...[/green]")
    time.sleep(1)
    
    cycle_count = 1
    start_time = datetime.now()
    
    try:
        with Live(generate_display(0, cycle_count, start_time), refresh_per_second=4) as live:
            while True:
                cycle_start = time.time()
                
                # 15分 = 900秒
                for elapsed in range(901):
                    # ディスプレイを更新
                    live.update(generate_display(elapsed, cycle_count, start_time))
                    
                    # 15分経過したら通知
                    if elapsed == 900:
                        show_notification(cycle_count)
                        play_notification_sound()
                        
                        # 次のサイクルへ
                        cycle_count += 1
                        start_time = datetime.now()
                        break
                    
                    # 1秒待機
                    time.sleep(1)
                    
    except KeyboardInterrupt:
        console.print("\n[yellow]タイマーを停止しました。[/yellow]")
        console.print(f"[cyan]合計 {cycle_count - 1} サイクル完了しました。[/cyan]")
        sys.exit(0)

if __name__ == "__main__":
    main()
