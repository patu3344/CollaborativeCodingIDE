from backend.runners.python_runner import PythonRunner
from backend.runners.java_runner import JavaRunner


class ExecutionManager:

    @staticmethod
    def run_python(code):

        return PythonRunner.run(code)

    @staticmethod
    def run_java(code, path):

        return JavaRunner.run(code, path)