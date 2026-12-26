import os


def get_files_info(working_directory: str, directory: str = ".") -> str:

    result = ""

    try:
        work_dir_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(work_dir_path, directory))
        valid_target_dir = os.path.commonpath([work_dir_path, target_dir])



        if directory == ".":
            result += 'Result for current directory:\n'
        elif directory != ".":
            result += f"Result for '{directory}' directory:\n"

        if valid_target_dir == work_dir_path:
            if os.path.isdir(target_dir):

                for item in os.listdir(target_dir):

                    if item.startswith("__"):
                        continue 

                    item_path = os.path.join(target_dir, item)
                    size = os.path.getsize(item_path)
                    is_dir = os.path.isdir(item_path)
                    result += f'- {item}: file_size={size} bytes, is_dir={is_dir}\n'

                return result    
            
            else:
                return f'Error: "{directory}" is not a directory'
        
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            

    except Exception as e:
        return f"Error: {e}"
    
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
