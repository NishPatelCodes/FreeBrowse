"""FreeBrowse entry point."""
import sys

from PyQt6.QtWidgets import QApplication

from backend.window import Browser


def main():
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
