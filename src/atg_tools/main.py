import typer
import shutil
from pathlib import Path
from rich.console import Console
from .config import CONFIG_DIR
from .features.sales import generate_sales_report
from .features.daily import send_daily_report

app = typer.Typer(help="Antigravity 業務効率化ツール")
console = Console()

@app.command()
def init():
    """
    【初回のみ】初期設定を行います。設定ファイルを生成します。
    """
    if not CONFIG_DIR.exists():
        CONFIG_DIR.mkdir()
        console.print(f"📁 設定フォルダを作成しました: [bold]{CONFIG_DIR}[/bold]")

    template_dir = Path(__file__).parent / "templates"

    # config.yaml のコピー
    target_config = CONFIG_DIR / "config.yaml"
    if not target_config.exists():
        shutil.copy(template_dir / "config.yaml", target_config)
        console.print(f"✨ 設定ファイルを作成しました: [bold green]{target_config}[/bold green]")
        console.print("👉 エディタで開いて、Slack IDなどを入力してください。")
    else:
        console.print("✅ config.yaml は既に存在します。")

    # credentials.json の雛形コピー
    target_cred = CONFIG_DIR / "credentials.json"
    if not target_cred.exists():
        shutil.copy(template_dir / "credentials.json.template", target_cred.with_name("credentials.json"))
        console.print(f"🔑 認証用ファイルを作成しました: [bold]{target_cred}[/bold]")
        console.print("👉 管理者から受け取ったJSONの中身をここに上書きしてください。")
    else:
        console.print("✅ credentials.json は既に存在します。")

@app.command()
def sales(client_name: str = typer.Argument(..., help="クライアント名")):
    """
    商談レポートを作成します。
    """
    generate_sales_report(client_name)

@app.command()
def daily():
    """
    日報用の集計を行い、Slackに投稿します。
    """
    send_daily_report()

if __name__ == "__main__":
    app()