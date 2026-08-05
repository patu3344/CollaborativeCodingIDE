from PySide6.QtCore import QTimer

from frontend.editor.file_manager import FileManager
from frontend.networking.websocket_client import WebSocketClient


class EditorController:

    def __init__(self, editor):

        self.editor = editor
        self.current_file = None

        # Prevent infinite update loop
        self.updating = False

        self.client = WebSocketClient()

        # Tell the client what to do when it receives a message
        self.client.on_message = self.on_server_message

        self.client.connect_to_server()

        self.editor.textChanged.connect(self.editor_changed)

    def open_file(self, path):

        self.current_file = path

        text = FileManager.read_file(path)

        self.editor.blockSignals(True)
        self.editor.setPlainText(text)
        self.editor.blockSignals(False)

    def save_file(self):

        if self.current_file:

            FileManager.save_file(
                self.current_file,
                self.editor.toPlainText()
            )

            print("💾 File Saved")

    def editor_changed(self):

        if self.updating:
            return

        text = self.editor.toPlainText()

        self.client.send_code(text)

    def on_server_message(self, text):

        # Update the editor safely on the Qt GUI thread
        QTimer.singleShot(0, lambda: self.apply_remote_text(text))

    def apply_remote_text(self, text):

        self.updating = True

        cursor = self.editor.textCursor()

        self.editor.blockSignals(True)
        self.editor.setPlainText(text)
        self.editor.setTextCursor(cursor)
        self.editor.blockSignals(False)

        self.updating = False