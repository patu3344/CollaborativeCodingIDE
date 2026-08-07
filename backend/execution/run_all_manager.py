import threading

from backend.execution.execution_manager import ExecutionManager


class RunAllManager:

    @staticmethod
    def run_python(code, output_callback):

        output = ExecutionManager.run_python(code)

        output_callback(
            "\n========== PYTHON ==========\n"
            + output
        )

    @staticmethod
    def run_java(code, path, output_callback):

        output = ExecutionManager.run_java(code, path)

        output_callback(
            "\n========== JAVA ==========\n"
            + output
        )

    @staticmethod
    def run_both(python_code, java_code, java_path, output_callback):

        python_thread = threading.Thread(
            target=RunAllManager.run_python,
            args=(python_code, output_callback)
        )

        java_thread = threading.Thread(
            target=RunAllManager.run_java,
            args=(java_code, java_path, output_callback)
        )

        python_thread.start()
        java_thread.start()

        python_thread.join()
        java_thread.join()