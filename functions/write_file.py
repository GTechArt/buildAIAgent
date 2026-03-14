import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path the file to write",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content write in the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

    if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
        return f'Error: Is not a regular file: "{file_path}"'

    list_dir = target_file.split("/")
    reconstruct_path = ""
    for i in range(1, len(list_dir) - 1):
        reconstruct_path += "/" + list_dir[i]
        os.makedirs(reconstruct_path, exist_ok=True)

    with open(target_file, "w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'