import os


class FileManager:

    @staticmethod
    def read_file(path):

        if not os.path.exists(path):
            return ""

        # Try UTF-8 first
        try:
            with open(path, "r", encoding="utf-8") as file:
                return file.read()

        except UnicodeDecodeError:
            pass

        # Fallback to Windows encoding
        try:
            with open(path, "r", encoding="cp1252") as file:
                return file.read()

        except UnicodeDecodeError:
            pass

        # Last fallback
        try:
            with open(path, "r", encoding="latin-1") as file:
                return file.read()

        except Exception:
            return "⚠ Unable to display this file.\nThe file is not a supported text format."

    @staticmethod
    def save_file(path, text):

        with open(path, "w", encoding="utf-8") as file:
            file.write(text)