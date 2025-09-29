import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="write file",
            ),
        },
    ),
)

def write_file_content(working_directory, file_path, content):

    try: 
        print('start')
        print(working_directory, file_path, content, 'args')
        abs_work = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(abs_work, file_path))

        if not full_path.startswith(abs_work + os.sep) and full_path != abs_work: 
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.exists(working_directory):
            os.makedirs(working_directory)

        print(file_path)

        with open(f'{working_directory}/{file_path}', "w") as f:
            f.write(content)

        
    except:

        return Exception(f"Error: {e}")

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'