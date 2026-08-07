import subprocess
import tempfile
import os


class JavaRunner:

    @staticmethod
    def run(code, original_path):

        try:

            class_name = os.path.splitext(
                os.path.basename(original_path)
            )[0]

            with tempfile.TemporaryDirectory() as temp_dir:

                java_file = os.path.join(
                    temp_dir,
                    class_name + ".java"
                )

                with open(java_file, "w", encoding="utf-8") as f:
                    f.write(code)

                compile_result = subprocess.run(
                    ["javac", java_file],
                    capture_output=True,
                    text=True
                )

                if compile_result.returncode != 0:
                    return compile_result.stderr

                run_result = subprocess.run(
                    ["java", "-cp", temp_dir, class_name],
                    capture_output=True,
                    text=True
                )

                if run_result.returncode != 0:
                    return run_result.stderr

                return run_result.stdout

        except Exception as e:
            return str(e)