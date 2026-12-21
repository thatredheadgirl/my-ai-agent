import os

def get_file_content(working_directory: str, file_path: str) -> str:

    try:
        work_dir_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_path, file_path))
        valid_target_file = os.path.commonpath([work_dir_path, target_file])

        if valid_target_file == work_dir_path:
            if os.path.isfile(target_file):

                MAX_CHARS = 10_000

                with open(target_file, "r") as file:
                    file_content_string = file.read(MAX_CHARS)
                
                    if file.read(1):
                        file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]' 

                return file_content_string

            else:
                return f'Error: File not found or is not a regular files: "{file_path}"'

        else:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    except Exception as e:
        return f'Error: {e}'
