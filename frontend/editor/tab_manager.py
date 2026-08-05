from PySide6.QtWidgets import QTextEdit


class TabManager:

    def __init__(self):

        self.tabs = {}

    def has_tab(self, path):

        return path in self.tabs

    def add_tab(self, path, editor):

        self.tabs[path] = editor

    def get_editor(self, path):

        return self.tabs[path]