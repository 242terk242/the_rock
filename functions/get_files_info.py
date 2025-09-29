import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    
    try: 
        print('start')
        print(working_directory, directory, 'args')
        abs_work = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(abs_work, directory))

        if not full_path.startswith(abs_work + os.sep) and full_path != abs_work: 
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(full_path): 
            return f'Error: "{directory}" is not a directory'

        return_string = ''

        names = os.listdir(full_path)
        for name in names:
            p = os.path.join(full_path, name) 
            return_string +=f'{name}\n'
       
    except:

        return Exception(f"Error: {e}")

    return return_string