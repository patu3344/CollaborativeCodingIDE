from PySide6.QtWidgets import QPlainTextEdit
from PySide6.QtGui import QFont


class OutputPanel(QPlainTextEdit):

    def __init__(self):
        super().__init__()

        self.setReadOnly(True)

        self.setFont(QFont("Consolas", 11))

        self.setMinimumHeight(180)

        self.setPlainText("=== OUTPUT PANEL ===\nReady...\n")

        self.setStyleSheet("""
            QPlainTextEdit{
                background:#111111;
                color:#00ff00;
                border-top:2px solid #444;
                padding:8px;
            }
        """)

    def append_output(self, text):
        self.appendPlainText(text)

    def clear_output(self):
        self.clear()