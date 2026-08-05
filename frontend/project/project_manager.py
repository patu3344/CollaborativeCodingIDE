from PySide6.QtWidgets import QFileDialog


class ProjectManager:

    def __init__(self):
        self.project_path = None

    def open_project(self):

        folder = QFileDialog.getExistingDirectory(
            None,
            "Open Project"
        )

        if folder:
            self.project_path = folder

        return self.project_path

    def get_project_path(self):
        return self.project_path