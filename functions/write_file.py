import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    
    try:
        work_dir_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_path, file_path))
        valid_target_dir = os.path.commonpath([work_dir_path, target_dir])

        if valid_target_dir == work_dir_path:
            if os.path.isdir(target_dir):
                return f'Error: Cannot write to "{file_path}" as it is a directory'
            else:
                try:
                    os.makedirs(os.path.dirname(target_dir), exist_ok = True)
                    with open(target_dir, "w") as f:
                        f.write(content)
                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

                except OSError as error:
                    return f'Error: os.makedirs unsuccessful; {error}'



        else:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'


    except Exception as e:
        return f"Error: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a specified file within the working directory (overwriting if the file exists)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file"
                },
            },
            "required": ["file_path", "content"],
        },
    },
}