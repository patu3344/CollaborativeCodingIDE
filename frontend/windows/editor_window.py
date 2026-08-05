import sys
import os

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QTextEdit,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QFrame,
    QPushButton,
    QTreeWidget,
    QTreeWidgetItem,
)

from PySide6.QtGui import QFont, QKeySequence, QShortcut

from frontend.editor.editor_controller import EditorController
from frontend.editor.project_explorer import ProjectExplorer


class EditorWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Collaborative Coding IDE")
        self.resize(1450, 850)

        self.setStyleSheet("""
            QMainWindow{
                background:#1E1E1E;
            }

            QFrame#sidebar{
                background:#333333;
            }

            QFrame#explorer{
                background:#252526;
            }

            QLabel{
                color:white;
                padding:8px;
                font-size:13px;
            }

            QTreeWidget{
                background:#252526;
                color:white;
                border:none;
                font-size:14px;
            }

            QTextEdit{
                background:#1E1E1E;
                color:white;
                border:none;
                padding:10px;
                font-size:15px;
            }

            QPushButton{
                background:#333333;
                color:white;
                border:none;
                font-size:20px;
            }

            QPushButton:hover{
                background:#444444;
            }
        """)

        # ---------------------------
        # Main Layout
        # ---------------------------

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout()
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(0)

        # ---------------------------
        # Sidebar
        # ---------------------------

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(60)

        sidebar_layout = QVBoxLayout(sidebar)

        for icon in ["📁","🔍","🌿","▶","⚙"]:
            button = QPushButton(icon)
            button.setFixedSize(45,45)
            sidebar_layout.addWidget(button)

        sidebar_layout.addStretch()

        # ---------------------------
        # Explorer
        # ---------------------------

        explorer = QFrame()
        explorer.setObjectName("explorer")
        explorer.setFixedWidth(280)

        explorer_layout = QVBoxLayout(explorer)

        title = QLabel("EXPLORER")

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)

        explorer_layout.addWidget(title)
        explorer_layout.addWidget(self.tree)

        self.load_project()

        self.tree.itemDoubleClicked.connect(self.open_tree_file)

        # ---------------------------
        # Editor
        # ---------------------------

        self.editor = QTextEdit()
        self.editor.setFont(QFont("Consolas",12))

        self.controller = EditorController(self.editor)

        shortcut = QShortcut(QKeySequence("Ctrl+S"), self)
        shortcut.activated.connect(self.controller.save_file)

        # ---------------------------

        layout.addWidget(sidebar)
        layout.addWidget(explorer)
        layout.addWidget(self.editor)

        central.setLayout(layout)

    def load_project(self):

        root = os.getcwd()

        root_item = QTreeWidgetItem([os.path.basename(root)])

        self.tree.addTopLevelItem(root_item)

        self.add_folder(root_item, root)

        root_item.setExpanded(True)

    def add_folder(self, parent, path):

        try:

            for item in sorted(os.listdir(path)):

                full_path = os.path.join(path, item)

                node = QTreeWidgetItem([item])

                node.setData(0, 1, full_path)

                parent.addChild(node)

                if os.path.isdir(full_path):

                    self.add_folder(node, full_path)

        except PermissionError:
            pass

    def open_tree_file(self, item):

        path = item.data(0,1)

        if path and os.path.isfile(path):

            self.controller.open_file(path)


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = EditorWindow()
    window.show()

    sys.exit(app.exec())