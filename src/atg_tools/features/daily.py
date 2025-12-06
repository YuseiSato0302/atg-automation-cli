import time
from rich.console import Console
from ..config import load_config

console = Console()

def send_daily_report():
    config = load_config()
    slack_channel = config.get('slack', {}).get('channel_id', '未設定')

    console.print("📊 [bold]本日のデータを集計中...[/bold]")

    # --- 実際の処理（Notion連携など）はここに記述 ---
    with console.status("[bold green]各ツールから進捗を集めています..."):
        time.sleep(1.5) # ダミー待機
    
    console.print(f"📨 Slackチャンネル ({slack_channel}) に投稿します...")
    console.print("✅ [bold green]日報の送信が完了しました！[/bold green]")