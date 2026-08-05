from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QPushButton
)


class ActivityBar(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("activityBar")
        self.setFixedWidth(60)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 10, 5, 10)
        layout.setSpacing(10)

        self.buttons = {}

        icons = {
            "Explorer": "📁",
            "Search": "🔍",
            "Git": "🌿",
            "Run": "▶",
            "Settings": "⚙"
        }

        for name, icon in icons.items():

            button = QPushButton(icon)
            button.setFixedSize(45, 45)

            self.buttons[name] = button

            layout.addWidget(button)

        layout.addStretch()