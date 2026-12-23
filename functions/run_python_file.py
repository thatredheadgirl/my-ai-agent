import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    
    try:

        # create the paths for working_directory, the target file's path, 
        # and the path to verify that the target file is in the wd
        work_dir_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(work_dir_path, file_path))
        valid_target_file = os.path.commonpath([work_dir_path, target_file])

        if valid_target_file == work_dir_path: #if these are the same then file is inside wd
            if os.path.isfile(target_file): #verify you're targeting a file and not a directory
                if target_file.endswith('.py'): #verify target file is a Python file

                    # if all 3 checks have passed then run following subprocess
                    command = ["python", target_file] #NOT the args passed to parent function
                
                    if args:
                        command.extend(args) #the args passed to the parent function

                    result = subprocess.run(command, cwd=work_dir_path, capture_output=True, text=True, timeout=30)
                    output =""
                    if result.returncode != 0:
                        output += f'Process exited with code {result.returncode}\n'
                    if not result.stdout and not result.stderr:
                        output += "No output produced\n"
                    if result.stdout:
                        output += f'STDOUT: {result.stdout}\n'
                    if result.stderr:
                        output += f'STDERR: {result.stderr}\n'
                    return output


                else:
                    return f'Error: "{file_path}" is not a Python file'
            else:
                return f'Error: "{file_path}" does not exist or is not a regular file'
        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    except Exception as e:
        return f'Error: executing Python file: {e}'
    
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Function containing the required subprocess to execute Python files within the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script"
                },
            },
            "required": ["file_path"],
        },
    },
}