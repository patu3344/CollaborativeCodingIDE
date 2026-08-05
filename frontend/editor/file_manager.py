import os


class FileManager:

    @staticmethod
    def read_file(path):
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as file:
                return file.read()

        return ""

    @staticmethod
    def save_file(path, text):
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)