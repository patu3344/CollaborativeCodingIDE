import sys
import os

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QTextEdit,
    QLabel,
    QPushButton,
    QFrame,
    QTreeWidget,
    QTreeWidgetItem,
    QHBoxLayout,
    QVBoxLayout,
    QSplitter,
)

from PySide6.QtGui import (
    QFont,
    QKeySequence,
    QShortcut,
)

from PySide6.QtCore import Qt

from frontend.editor.editor_controller import EditorController
from frontend.ui.output_panel import OutputPanel
from backend.execution.execution_manager import ExecutionManager
from backend.execution.run_all_manager import RunAllManager


class EditorWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Collaborative Coding IDE")
        self.resize(1500, 900)

        self.setStyleSheet("""
            QMainWindow{
                background:#1e1e1e;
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
                background:#1e1e1e;
                color:white;
                border:none;
                padding:10px;
                font-size:15px;
            }

            QPushButton{
                background:#333333;
                color:white;
                border:none;
                font-size:18px;
            }

            QPushButton:hover{
                background:#444444;
            }
        """)

        # -----------------------
        # Central Widget
        # -----------------------

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # -----------------------
        # Sidebar
        # -----------------------

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(60)

        sidebar_layout = QVBoxLayout(sidebar)

        self.folder_btn = QPushButton("📁")
        self.search_btn = QPushButton("🔍")
        self.git_btn = QPushButton("🌿")
        self.run_btn = QPushButton("▶")
        self.run_all_btn = QPushButton("⏩")
        self.settings_btn = QPushButton("⚙")

        buttons = [
            self.folder_btn,
            self.search_btn,
            self.git_btn,
            self.run_btn,
            self.run_all_btn,
            self.settings_btn
        ]

        for button in buttons:
            button.setFixedSize(45,45)
            sidebar_layout.addWidget(button)

        sidebar_layout.addStretch()

        # -----------------------
        # Explorer
        # -----------------------

        explorer = QFrame()
        explorer.setObjectName("explorer")
        explorer.setFixedWidth(300)

        explorer_layout = QVBoxLayout(explorer)

        title = QLabel("EXPLORER")

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)

        explorer_layout.addWidget(title)
        explorer_layout.addWidget(self.tree)

        self.load_project()

        self.tree.itemDoubleClicked.connect(self.open_tree_file)

        # -----------------------
        # Editor
        # -----------------------

        self.editor = QTextEdit()
        self.editor.setFont(QFont("Consolas", 12))

        self.controller = EditorController(self.editor)

        shortcut = QShortcut(QKeySequence("Ctrl+S"), self)
        shortcut.activated.connect(self.controller.save_file)

        # -----------------------
        # Output Panel
        # -----------------------

        self.output_panel = OutputPanel()
        self.run_btn.clicked.connect(self.run_code)
        self.run_all_btn.clicked.connect(self.run_all)

        # -----------------------
        # Splitter
        # -----------------------

        splitter = QSplitter(Qt.Vertical)

        splitter.addWidget(self.editor)
        splitter.addWidget(self.output_panel)

        splitter.setSizes([700, 200])

        # -----------------------
        # Right Side
        # -----------------------

        right_widget = QWidget()

        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)

        right_layout.addWidget(splitter)

        # -----------------------
        # Main Layout
        # -----------------------

        main_layout.addWidget(sidebar)
        main_layout.addWidget(explorer)
        main_layout.addWidget(right_widget)

        central.setLayout(main_layout)
            # ----------------------------------------------------
    # Load Project
    # ----------------------------------------------------

    def load_project(self):

        root = os.getcwd()

        root_item = QTreeWidgetItem([os.path.basename(root)])

        self.tree.clear()

        self.tree.addTopLevelItem(root_item)

        self.add_folder(root_item, root)

        root_item.setExpanded(True)

    # ----------------------------------------------------
    # Add Folder
    # ----------------------------------------------------

    def add_folder(self, parent, path):

        try:

            items = sorted(os.listdir(path))

            for item in items:

                full_path = os.path.join(path, item)

                node = QTreeWidgetItem([item])

                node.setData(0, Qt.UserRole, full_path)

                parent.addChild(node)

                if os.path.isdir(full_path):
                    self.add_folder(node, full_path)

        except PermissionError:
            pass

        except Exception as e:
            print("Explorer Error:", e)

    # ----------------------------------------------------
    # Open File
    # ----------------------------------------------------

    def open_tree_file(self, item):

        path = item.data(0, Qt.UserRole)

        if path and os.path.isfile(path):

            try:
                self.controller.open_file(path)

            except Exception as e:
                print("Open File Error:", e)

    # ----------------------------------------------------
    # Output Functions
    # ----------------------------------------------------

    def print_output(self, text):

        self.output_panel.append_output(text)

    def clear_output(self):

        self.output_panel.clear_output()
    
    def run_code(self):
    
        if not self.controller.current_file:

            self.output_panel.clear_output()
            self.output_panel.append_output("Open a file first.")
            return

        path = self.controller.current_file

        extension = os.path.splitext(path)[1].lower()

        code = self.editor.toPlainText()

        self.output_panel.clear_output()

        if extension == ".py":

            output = ExecutionManager.run_python(code)

            self.output_panel.append_output(output)

        elif extension == ".java":

            output = ExecutionManager.run_java(code, path)

            self.output_panel.append_output(output)

        else:

            self.output_panel.append_output(
                "Unsupported file type : " + extension
            )

    def run_all(self):
        
        import os

        python_code = None
        java_code = None
        java_path = None

        for root, dirs, files in os.walk(os.getcwd()):

            for file in files:

                full_path = os.path.join(root, file)

                if file.endswith(".py") and python_code is None:

                    with open(full_path, "r", encoding="utf-8") as f:
                        python_code = f.read()

                elif file.endswith(".java") and java_code is None:

                    with open(full_path, "r", encoding="utf-8") as f:
                        java_code = f.read()

                    java_path = full_path

        self.output_panel.clear_output()

        if python_code and java_code:

            RunAllManager.run_both(
                python_code,
                java_code,
                java_path,
                self.output_panel.append_output
            )

        else:

            self.output_panel.append_output(
                "Python or Java file not found."
            )

# --------------------------------------------------------
# Main
# --------------------------------------------------------

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = EditorWindow()

    window.show()

    sys.exit(app.exec())