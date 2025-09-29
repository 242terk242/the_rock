import os,sys
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="run python file",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):

    try: 
        print('start')
        print(working_directory, file_path, args, 'args')
        abs_work = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(abs_work, file_path))

        if not full_path.startswith(abs_work + os.sep) and full_path != abs_work: 
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        completed = subprocess.run([sys.executable, full_path] + args, cwd=working_directory, capture_output=True, timeout=30, text=True)

        out = completed.stdout.strip()
        err = completed.stderr.strip()
        return_string=''
        
        if out == None and err == None:
            return 'No output produced.'
        else:
            return_string = f"STDOUT: {out}\nSTDERR: {err}"
        
        if completed.returncode != 0:
            return_string + ' Process exited with code X'

    except:

        return f"Error: executing Python file: {e}"

    return return_string