from PySide6.QtWidgets import QPlainTextEdit
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt


class CodeEditor(QPlainTextEdit):

    def __init__(self):
        super().__init__()

        # Font
        self.setFont(QFont("Consolas", 12))

        # Tabs = 4 spaces
        self.setTabStopDistance(40)

        # No word wrap
        self.setLineWrapMode(QPlainTextEdit.NoWrap)

        # Cursor width
        self.setCursorWidth(2)

        # Dark theme
        self.setStyleSheet("""
            QPlainTextEdit{
                background:#1e1e1e;
                color:white;
                border:none;
                selection-background-color:#264F78;
            }
        """)