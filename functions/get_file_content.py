import os
from config import *
from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):
    def is_inside_string(base, target):
        try:
            base = os.path.realpath(base)
            target = os.path.realpath(target)
        except Exception as e:
            return False
        base = base.rstrip(os.sep) + os.sep
        target = target.rstrip(os.sep) + os.sep
        return target == base or target.startswith(base)
    try:
        abs_full_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_working_directory = os.path.abspath(working_directory)

        if not is_inside_string(abs_working_directory, abs_full_file_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_full_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(abs_full_file_path, "r") as f: 
            file_content_string = f.read(CHAR_LIMIT)
    except Exception as e:
        return f"Error: {e}"
    
    return file_content_string

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the content of a file up to maximum of 10000 chars",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to get the contents from, relative to the working directory.",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a .py file and prints its outputs",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to run the .py file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The optional arguments to pass to the python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Single argument to pass to the python file"
                )
            ),
        },
        required=["file_path"]
    ),
)


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to an existing file or if it doesn\'t exist, it creates it and writes to it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that the function will write to the file",
            ),
        },
        required=["file_path", "content"]
    ),
)





available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)