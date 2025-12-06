import yaml
import sys
from pathlib import Path
from rich.console import Console

console = Console()

# 設定ファイルの保存先: ~/.atg/
CONFIG_DIR = Path.home() / ".atg"
CONFIG_PATH = CONFIG_DIR / "config.yaml"
CREDENTIALS_PATH = CONFIG_DIR / "credentials.json"

def load_config():
    """設定ファイル(config.yaml)を読み込みます"""
    if not CONFIG_PATH.exists():
        console.print("[bold red]❌ エラー: 設定ファイルが見つかりません。[/bold red]")
        console.print("以下のコマンドを実行して、初期設定を行ってください：")
        console.print("  [green]atg init[/green]")
        sys.exit(1)
    
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def get_credentials_path():
    """認証情報(credentials.json)のパスを返します"""
    if not CREDENTIALS_PATH.exists():
        console.print("[bold red]❌ エラー: credentials.json が見つかりません。[/bold red]")
        console.print(f"管理者から配布されたファイルをここに置いてください: {CONFIG_DIR}")
        sys.exit(1)
    return str(CREDENTIALS_PATH)