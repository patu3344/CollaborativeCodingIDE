import subprocess
import tempfile
import os


class PythonRunner:

    @staticmethod
    def run(code: str):

        try:
            # Create a temporary Python file
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".py",
                mode="w",
                encoding="utf-8"
            ) as file:

                file.write(code)
                filename = file.name

            # Execute the file
            result = subprocess.run(
                ["python", filename],
                capture_output=True,
                text=True,
                timeout=10
            )

            # Delete the temporary file
            os.remove(filename)

            if result.returncode == 0:
                return result.stdout

            return result.stderr

        except Exception as e:
            return str(e)