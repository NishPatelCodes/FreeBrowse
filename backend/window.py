"""Main browser window: sidebar | (toolbar / page)."""
from PyQt6.QtWidgets import QHBoxLayout, QMainWindow, QVBoxLayout, QWidget
from PyQt6.QtWebChannel import QWebChannel
from PyQt6.QtWebEngineWidgets import QWebEngineView

from backend.bridge import Bridge
from backend.pages import (
    BASE_URL,
    HOME_HTML,
    HOME_URL,
    SIDEBAR_HTML,
    SIDEBAR_URL,
    TOOLBAR_HTML,
)


class Browser(QMainWindow):
    TOOLBAR_HEIGHT = 56
    SIDEBAR_WIDTH = 260

    def __init__(self):
        super().__init__()

        self.browser = QWebEngineView()
        self.browser.setHtml(HOME_HTML, HOME_URL)

        self.bridge = Bridge(self.browser)
        self.bridge.toggle_sidebar_cb = self.toggle_sidebar
        self.channel = QWebChannel()
        self.channel.registerObject("bridge", self.bridge)

        # --- React toolbar ---
        self.toolbar_view = QWebEngineView()
        self.toolbar_view.setFixedHeight(self.TOOLBAR_HEIGHT)
        self.toolbar_view.page().setWebChannel(self.channel)
        self.toolbar_view.setHtml(TOOLBAR_HTML, BASE_URL)

        # --- React sidebar (hidden until toggled) ---
        self.sidebar_view = QWebEngineView()
        self.sidebar_view.setFixedWidth(self.SIDEBAR_WIDTH)
        self.sidebar_view.page().setWebChannel(self.channel)
        self.sidebar_view.setHtml(SIDEBAR_HTML, SIDEBAR_URL)
        self.sidebar_view.hide()

        # Keep the React UI in sync with the page
        self.browser.urlChanged.connect(self._on_url_changed)
        self.browser.titleChanged.connect(self.bridge.record_title)
        self.browser.loadProgress.connect(self.bridge.progressChanged.emit)
        self.browser.loadFinished.connect(
            lambda ok: self.bridge.progressChanged.emit(100)
        )

        # --- Layout: sidebar | (toolbar / page) ---
        right = QWidget()
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)
        right_layout.addWidget(self.toolbar_view)
        right_layout.addWidget(self.browser, 1)

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.sidebar_view)
        layout.addWidget(right, 1)

        self.setCentralWidget(central)
        self.setStyleSheet("QMainWindow { background-color: #0a0a0a; }")
        self.setWindowTitle("FreeBrowse")
        self.resize(1200, 800)

    def toggle_sidebar(self):
        self.sidebar_view.setVisible(not self.sidebar_view.isVisible())

    def _on_url_changed(self, url):
        url_str = url.toString()
        self.bridge.urlChanged.emit(url_str)
        self.bridge.record_visit(url_str)
