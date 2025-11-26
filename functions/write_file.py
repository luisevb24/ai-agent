import os

def write_file(working_directory, file_path, content):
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
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(abs_full_file_path):
            os.makedirs(os.path.dirname(abs_full_file_path), exist_ok=True)

        with open(abs_full_file_path, "w") as f:
            f.write(content)    

    except Exception as e:
        return f"Error: {e}"
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'