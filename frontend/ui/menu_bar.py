from PySide6.QtGui import QAction


class IDEMenuBar:

    def __init__(self, window):

        self.window = window

        menu = window.menuBar()

        self.file_menu = menu.addMenu("File")
        self.edit_menu = menu.addMenu("Edit")
        self.view_menu = menu.addMenu("View")
        self.run_menu = menu.addMenu("Run")
        self.terminal_menu = menu.addMenu("Terminal")
        self.help_menu = menu.addMenu("Help")

        self.open_project = QAction("Open Project", window)

        self.file_menu.addAction(self.open_project)