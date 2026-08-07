from backend.execution.execution_manager import ExecutionManager

code = """
print("Hello Python")
"""

output = ExecutionManager.run_python(code)

print(output)