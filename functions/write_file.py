import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try: 
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))
        valid_file_path = os.path.commonpath([working_file_abs, target_file])
    #variables to use for the if statements
        if not valid_file_path == working_file_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as f:
             f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Could not overwrite file: {e}'



schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Pulls a specific file from the working dictionary and will update said file with the content provided in the arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read the specific file, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "What will be used to overwrite the existing content in file_path",
                }
            },
            "required": ["file_path", "content"],
        },
    },
}