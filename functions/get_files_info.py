import os

def get_files_info(working_directory, directory="."):
    result_string = ""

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
        full_directory = os.path.join(working_directory, directory)
        abs_full_directory = os.path.abspath(full_directory)
        abs_working_directory = os.path.abspath(working_directory)
    except Exception as e:
        return f"Error: {e}"
    
    if not is_inside_string(abs_working_directory, abs_full_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    try:
        if not os.path.isdir(abs_full_directory):
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f"Error: {e}"

    try:
        directory_contents = os.listdir(abs_full_directory)
    except Exception as e:
        return f"Error: {e}"

    try:
        for file in directory_contents:
            full_path = os.path.join(abs_full_directory, file)
        
            if os.path.isfile(full_path):
                size = os.path.getsize(full_path)
                result_string += f"- {file}: file_size={size} bytes, is_dir=False\n"
            else:
                size = os.path.getsize(full_path)
                result_string += f"- {file}: file_size={size} bytes, is_dir=True\n"
    except Exception as e:
        return f"Error: {e}"

    return result_string
