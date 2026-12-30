import json
from textual.app import App, ComposeResult
from pathlib import Path
from textual.binding import Binding
from textual.widgets import Footer, Label   


BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = json.loads((BASE_DIR / "config.json").read_text(encoding="utf-8"))

class MenuRender(App):

    CSS_PATH = "theme.tcss"

    BINDINGS = [
        Binding(key="q", action="quit", description="Quit the app"),
        Binding(  
        key="question_mark",  
        action="help",
        description="Show help screen",
        key_display="?",
        )
    ]

    def __init__(self) -> None:
        super().__init__()
        self.console_title = CONFIG_FILE.get("title", "EPICMEGACONSOLE")

    def on_mount(self) -> None:
        self.screen.styles.width, self.screen.styles.height = CONFIG_FILE["display"]["width"], CONFIG_FILE["display"]["height"]

    def compose(self) -> ComposeResult:
        yield Footer()
        yield Label(self.console_title, id="MENUTITLE")

if __name__ == "__main__":
    MenuRender().run()