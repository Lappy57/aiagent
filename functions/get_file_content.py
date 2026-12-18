import os
from config import CHARACTER_LIMIT

def get_file_content(working_directory: str, file_path: str) -> str:
    try:    
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))
        valid_file_path = os.path.commonpath([working_file_abs, target_file])
    #variables to use for the if statements
        if not valid_file_path == working_file_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file) as f:
            initial_read = f.read(CHARACTER_LIMIT)
            addtl = f.read(1)
            if addtl:
                initial_read += f'[...File "{file_path}" truncated at {CHARACTER_LIMIT} characters]'
        return initial_read
    except Exception as e:
        return f"Error: could not read file: {e}"
    

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Pulls a specific file from the working dictionary and will read the target file with a character limit",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read the specific file, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}