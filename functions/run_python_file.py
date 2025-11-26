import os
import subprocess
import sys

def run_python_file(working_directory, file_path, args=[]):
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
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_full_file_path):
            return f'Error: File "{file_path}" not found.'
        
        if not abs_full_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        result = subprocess.run([sys.executable, abs_full_file_path, *args], capture_output=True, timeout=30,text=True)

        if result.returncode != 0:
            return f"STDOUT:{result.stdout}\nSTDERR:{result.stderr}\nProcess exited with code {result.returncode}"
        if not result.stdout and not result.stderr:
            return f"No output produced."
        return f"STDOUT:{result.stdout}\nSTDERR:{result.stderr}"
    
    except Exception as e:
        return f"Error: executing Python file: {e}"