import os, sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="file content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="list content",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):

    try:
        abs_work = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(abs_work, file_path))
    
        if not full_path.startswith(abs_work + os.sep) and full_path != abs_work: 
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path): 
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        
        file_content_string = ''

        with open(full_path, "r") as f:
            file_content_string = f"{f.read(MAX_CHARS)} ...File {file_path} truncated at {MAX_CHARS} characters"
    
    except:
        return Exception(f"Error: {e}")

    return file_content_string