"""Loading of frontend HTML pages served to the embedded web views."""
from pathlib import Path

from PyQt6.QtCore import QUrl

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

BASE_URL = QUrl("https://freebrowse.local/")
HOME_URL = QUrl("https://freebrowse.local/home")
SIDEBAR_URL = QUrl("https://freebrowse.local/sidebar")


def load_page(name: str) -> str:
    return (FRONTEND_DIR / name).read_text(encoding="utf-8")


TOOLBAR_HTML = load_page("toolbar.html")
SIDEBAR_HTML = load_page("sidebar.html")
HOME_HTML = load_page("home.html")
