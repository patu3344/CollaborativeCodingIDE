from PySide6.QtWidgets import (
    QPlainTextEdit,
    QTextEdit,
)

from PySide6.QtGui import (
    QFont,
    QColor,
    QTextFormat,
    QTextCursor,
    QPainter,
)

from PySide6.QtCore import (
    QRect,
    QSize,
    Qt,
)

from frontend.editor.line_number_area import LineNumberArea


class CodeEditor(QPlainTextEdit):

    def __init__(self):
        super().__init__()

        # Font
        self.setFont(QFont("Consolas", 12))

        # Tabs
        self.setTabStopDistance(40)

        # No Word Wrap
        self.setLineWrapMode(QPlainTextEdit.NoWrap)

        # Cursor Width
        self.setCursorWidth(2)

        # Theme
        self.setStyleSheet("""
            QPlainTextEdit{
                background:#1e1e1e;
                color:white;
                border:none;
                selection-background-color:#264F78;
            }
        """)

        # Line Numbers
        self.line_number_area = LineNumberArea(self)

        self.blockCountChanged.connect(self.update_line_number_area_width)
        self.updateRequest.connect(self.update_line_number_area)
        self.cursorPositionChanged.connect(self.highlight_current_line)

        self.update_line_number_area_width(0)
        self.highlight_current_line()

    # ----------------------------------------------------
    # Line Number Width
    # ----------------------------------------------------

    def line_number_area_size(self):
        return QSize(50, 0)

    def update_line_number_area_width(self, _):
        self.setViewportMargins(50, 0, 0, 0)

    # ----------------------------------------------------
    # Update
    # ----------------------------------------------------

    def update_line_number_area(self, rect, dy):

        if dy:
            self.line_number_area.scroll(0, dy)

        else:
            self.line_number_area.update(
                0,
                rect.y(),
                self.line_number_area.width(),
                rect.height()
            )

        if rect.contains(self.viewport().rect()):
            self.update_line_number_area_width(0)

    # ----------------------------------------------------
    # Resize
    # ----------------------------------------------------

    def resizeEvent(self, event):
        super().resizeEvent(event)

        cr = self.contentsRect()

        self.line_number_area.setGeometry(
            QRect(
                cr.left(),
                cr.top(),
                self.line_number_area_size().width(),
                cr.height()
            )
        )

    # ----------------------------------------------------
    # Paint Line Numbers
    # ----------------------------------------------------

    def line_number_area_paint_event(self, event):

        painter = QPainter(self.line_number_area)

        painter.fillRect(event.rect(), QColor("#252526"))

        block = self.firstVisibleBlock()
        block_number = block.blockNumber()

        top = int(
            self.blockBoundingGeometry(block)
            .translated(self.contentOffset())
            .top()
        )

        bottom = top + int(self.blockBoundingRect(block).height())

        while block.isValid() and top <= event.rect().bottom():

            if block.isVisible() and bottom >= event.rect().top():

                number = str(block_number + 1)

                painter.setPen(QColor("#858585"))

                painter.drawText(
                    0,
                    top,
                    self.line_number_area.width() - 10,
                    self.fontMetrics().height(),
                    Qt.AlignRight,
                    number,
                )

            block = block.next()

            top = bottom

            bottom = top + int(
                self.blockBoundingRect(block).height()
            )

            block_number += 1

    # ----------------------------------------------------
    # Highlight Current Line
    # ----------------------------------------------------

    def highlight_current_line(self):

        if self.isReadOnly():
            return

        selection = QTextEdit.ExtraSelection()

        line_color = QColor("#2A2D2E")

        selection.format.setBackground(line_color)

        selection.format.setProperty(
            QTextFormat.FullWidthSelection,
            True
        )

        selection.cursor = self.textCursor()

        selection.cursor.clearSelection()

        self.setExtraSelections([selection])