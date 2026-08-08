"""QWebChannel bridge between the Python backend and the React frontend."""
import json
from datetime import datetime

from PyQt6.QtCore import QObject, QUrl, pyqtSignal, pyqtSlot
from PyQt6.QtWebEngineWidgets import QWebEngineView

from backend.pages import HOME_HTML, HOME_URL


class Bridge(QObject):
    urlChanged = pyqtSignal(str)
    progressChanged = pyqtSignal(int)
    historyChanged = pyqtSignal(str)

    MAX_HISTORY = 30

    def __init__(self, browser: QWebEngineView):
        super().__init__()
        self.browser = browser
        self.history = []
        self.toggle_sidebar_cb = None

    # --- History tracking (called from the window) ---

    def record_visit(self, url: str):
        if url.startswith("https://freebrowse.local"):
            return
        if self.history and self.history[0]["url"] == url:
            return
        self.history.insert(0, {
            "url": url,
            "title": url,
            "time": datetime.now().strftime("%H:%M"),
        })
        del self.history[self.MAX_HISTORY:]
        self._emit_history()

    def record_title(self, title: str):
        if self.history and title:
            self.history[0]["title"] = title
            self._emit_history()

    def _emit_history(self):
        self.historyChanged.emit(json.dumps(self.history))

    # --- Slots callable from the frontend ---

    @pyqtSlot()
    def requestHistory(self):
        self._emit_history()

    @pyqtSlot()
    def toggleSidebar(self):
        if self.toggle_sidebar_cb:
            self.toggle_sidebar_cb()

    @pyqtSlot()
    def goBack(self):
        self.browser.back()

    @pyqtSlot()
    def goForward(self):
        self.browser.forward()

    @pyqtSlot()
    def doReload(self):
        self.browser.reload()

    @pyqtSlot()
    def goHome(self):
        self.browser.setHtml(HOME_HTML, HOME_URL)

    @pyqtSlot(str)
    def navigate(self, text: str):
        text = text.strip()
        if not text:
            return
        if not text.startswith(("http://", "https://")):
            text = "https://" + text
        self.browser.setUrl(QUrl(text))
