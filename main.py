import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file_content import schema_write_file
from functions.run_python_file import schema_run_python_file
from call_function import call_function
from pathlib import Path

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
contents = sys.argv[1]
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

messages = [
    types.Content(role="user", parts=[types.Part(text=contents)]),
]

call_count = 20

for i in range(0, call_count):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )

        print(response)

        for item in response.candidates:
            for part in item.content.parts:

                if part.text is not None:
                    messages.append(types.Content(role="model", parts=[types.Part(text=part.text)]))
                elif part.function_call is not None:
                    messages.append(types.Content(role="model", parts=[types.Part(function_call=part.function_call)]))
                    # python
                    verbose = "--verbose" in sys.argv[1:]
                    run_result = call_function(part.function_call, verbose=verbose)

                    if part.function_call.name is not None:
                        messages.append(types.Content(role="user", parts=[types.Part(function_response={"name": part.function_call.name, "response": run_result.model_dump()})]))

                        # python
                        messages.append(
                        types.Content(
                        role="user",
                        parts=[
                        types.Part(
                        function_response={
                        "name": part.function_call.name,
                        "response": run_result.model_dump()  # not dict()
                        }
                        )
                        ],
                        )
                        )

                    client.models.generate_content(
                        model="gemini-2.0-flash-001",
                        contents=messages,
                        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )
       
        # python
        saw_function_call = False
        for cand in response.candidates:
            for part in cand.content.parts:
                if part.function_call is not None:
                    saw_function_call = True
        # after processing and possibly executing tools:
        if response.text and not saw_function_call:
            print("Final response:")
            print(response.text)
            break

    except:
        raise Exception('Issues in response messages')


def main():

    if not sys.argv[1:]:
        sys.exit(1)
    else:
        print(f"{sys.argv}")
        user_prompt = sys.argv[1]
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.prompt_token_count}")
        print("------------------------------------------------")
        print(f"User prompt: {user_prompt}")

if __name__ == "__main__":
    main()

