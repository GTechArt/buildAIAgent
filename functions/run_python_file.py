import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run a python file for testing with return code stdout and stderr",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):

    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

    if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_file]

    try:
        completed_process = subprocess.run(command, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True, timeout=30)
    except Exception as e:
        return f"Error: executing Python file: {e}"

    output_string = ""
    if completed_process.stderr != 0:
        output_string = f"Process exited with code {completed_process.stderr}"
    
    if completed_process.stdout == None or completed_process.stderr:
        output_string = f"No output produced"
    
    output_string =f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"

    return output_string