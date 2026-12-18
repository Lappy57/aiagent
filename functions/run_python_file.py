import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))
        valid_target_file = os.path.commonpath([working_file_abs, target_file])
        #variables to use for the if statements
        if not valid_target_file == working_file_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file.endswith(".py") is False:
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, cwd=working_file_abs, capture_output=True, text=True, timeout=30)
        parts = []
        if completed_process.returncode != 0:
            parts.append(f"Process exited with code {completed_process.returncode}")
        if not completed_process.stdout and not completed_process.stderr:
            parts.append("No output produced")
        else:
            if completed_process.stdout:
                parts.append(f"STDOUT: {completed_process.stdout}")
            if completed_process.stderr:
                parts.append(f"STDERR: {completed_process.stderr}")
        return "\n".join(parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Pulls a specific pythonn file from the working dictionary and will complete the main.py function within the file. Will not work with other types of files",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read the specific file, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": "an optional variable that is provided within the arguments; will be provided initially"
                }
            },

            "required": ["file_path"],
        },
    },
}