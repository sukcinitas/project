import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Arguments for file execution"
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    abs_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, abs_file_path]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if not abs_file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", abs_file_path]
    if args:
        command.extend(args)

    try:
        output = ''
        process = subprocess.run(args=command, capture_output=True, text=True, timeout=30, cwd=working_dir_abs)
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"
        if process.stdout:
            output += f'STDOUT: {process.stdout}\n'
        if process.stderr:
            output += f'STDERR: {process.stderr}\n'
        if not bool(process.stdout) and not bool(process.stderr):
            output += 'No output produced'
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"