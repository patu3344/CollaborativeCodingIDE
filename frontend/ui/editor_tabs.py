from PySide6.QtWidgets import QTabWidget
from frontend.editor.code_editor import CodeEditor
from PySide6.QtGui import QFont


class EditorTabs(QTabWidget):

    def __init__(self):
        super().__init__()

        self.open_editors = {}

        self.setTabsClosable(True)
        self.tabCloseRequested.connect(self.close_tab)

    def open_file(self, path, text):

        # Already opened
        if path in self.open_editors:
            self.setCurrentWidget(self.open_editors[path])
            return self.open_editors[path]

        editor = CodeEditor()

        editor.setFont(QFont("Consolas", 12))
        editor.setPlainText(text)

        filename = path.split("/")[-1].split("\\")[-1]

        self.addTab(editor, filename)
        self.setCurrentWidget(editor)

        self.open_editors[path] = editor

        return editor

    def current_editor(self):
        return self.currentWidget()

    def current_file(self):

        editor = self.currentWidget()

        for path, widget in self.open_editors.items():
            if widget == editor:
                return path

        return None

    def close_tab(self, index):

        widget = self.widget(index)

        remove_path = None

        for path, editor in self.open_editors.items():
            if editor == widget:
                remove_path = path
                break

        if remove_path:
            del self.open_editors[remove_path]

        self.removeTab(index)