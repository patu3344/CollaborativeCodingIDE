import os

from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel,
    QTreeWidget,
    QTreeWidgetItem
)


class ExplorerPanel(QFrame):

    def __init__(self):

        super().__init__()

        self.setObjectName("explorerPanel")
        self.setFixedWidth(280)

        layout = QVBoxLayout(self)

        title = QLabel("EXPLORER")

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)

        layout.addWidget(title)
        layout.addWidget(self.tree)

    def load_project(self, project_path):

        self.tree.clear()

        root_name = os.path.basename(project_path)

        root = QTreeWidgetItem([root_name])
        root.setData(0, 1, project_path)

        self.tree.addTopLevelItem(root)

        self._load_folder(root, project_path)

        root.setExpanded(True)

    def _load_folder(self, parent, path):

        try:

            items = sorted(os.listdir(path))

            for item in items:

                full_path = os.path.join(path, item)

                node = QTreeWidgetItem([item])
                node.setData(0, 1, full_path)

                parent.addChild(node)

                if os.path.isdir(full_path):
                    self._load_folder(node, full_path)

        except PermissionError:
            pass