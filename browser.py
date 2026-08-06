import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLineEdit, QToolBar, QProgressBar
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QAction


class Browser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("https://www.google.com"))

        # --- Address bar ---
        self.address_bar = QLineEdit()
        self.address_bar.returnPressed.connect(self.navigate_to_url)

        # --- Toolbar with nav buttons ---
        nav_bar = QToolBar("Navigation")
        self.addToolBar(nav_bar)

        back_btn = QAction("←", self)
        back_btn.triggered.connect(self.browser.back)
        nav_bar.addAction(back_btn)

        forward_btn = QAction("→", self)
        forward_btn.triggered.connect(self.browser.forward)
        nav_bar.addAction(forward_btn)

        reload_btn = QAction("⟳", self)
        reload_btn.triggered.connect(self.browser.reload)
        nav_bar.addAction(reload_btn)

        home_btn = QAction("🏠", self)
        home_btn.triggered.connect(self.navigate_home)
        nav_bar.addAction(home_btn)

        nav_bar.addWidget(self.address_bar)

        # --- Progress bar ---
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumHeight(3)
        self.progress_bar.setTextVisible(False)

        self.browser.loadProgress.connect(self.progress_bar.setValue)
        self.browser.loadStarted.connect(lambda: self.progress_bar.show())
        self.browser.loadFinished.connect(lambda: self.progress_bar.hide())

        # --- Layout ---
        self.setCentralWidget(self.browser)
        self.addToolBar(self.progress_bar_toolbar())

        self.setWindowTitle("My Browser")
        self.resize(1200, 800)

    def progress_bar_toolbar(self):
        bar = QToolBar()
        bar.addWidget(self.progress_bar)
        return bar

    def navigate_to_url(self):
        url_text = self.address_bar.text().strip()

        if not url_text.startswith(("http://", "https://")):
            url_text = "https://" + url_text

        self.browser.setUrl(QUrl(url_text))

    def navigate_home(self):
        self.browser.setUrl(QUrl("https://www.google.com"))


app = QApplication(sys.argv)
window = Browser()
window.show()
app.exec()