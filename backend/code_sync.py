class CodeSync:
    def __init__(self):
        self.current_code = ""

    def update_code(self, code):
        self.current_code = code

    def get_code(self):
        return self.current_code