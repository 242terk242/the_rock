import os
from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file_content import write_file_content

function_dict = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "run_python": run_python_file,
    "write_file_content": write_file_content,
    "run_python_file": run_python_file
    }

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    kwargs = dict(function_call_part.args or {})
    kwargs["working_directory"] = "./calculator"

    if verbose:
        print(f"Calling function: {function_name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_name}")

    fn = function_dict.get(function_name)
    if fn is None:
        return types.Content(
            role="tool",
            parts=[types.Part.from_function_response(
                name=function_name,
                response={"error": f"Unknown function: {function_name}"},
            )],
        )   

    # normalize args by function name
    if function_name in ("get_file_content",):
        # model may send {"directory": "..."} but function expects "path"
        if "directory" in kwargs and "path" not in kwargs:
            kwargs["path"] = kwargs.pop("directory")

    if function_name in ("get_files_info",):
        # expects "directory"
        pass

    if function_name in ("write_file_content",):
        # ensure it has "path" and "content" (model usually provides these)
        pass

    if function_name in ("run_python", "run_python_file"):
        # expects something like "directory" or "path" to the script and maybe "args"
        # leave as-is since your schema guided it
        pass

    function_result = fn(**kwargs)

    return types.Content(
        role="tool",
        parts=[types.Part.from_function_response(
            name=function_name,
            response={"result": function_result},
        )],
    )