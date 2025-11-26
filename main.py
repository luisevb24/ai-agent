import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from config import *
from functions.get_file_content import available_functions
from functions.call_function import call_function

def generate_content_step(client, messages, verbose):
    generated_content = client.models.generate_content(
        model="gemini-2.0-flash-001", 
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions],
                                           system_instruction=system_prompt)
        )
    for candidate in generated_content.candidates:
        messages.append(candidate.content)

    tool_parts = []
    if generated_content.function_calls is not None:
        for function_call in generated_content.function_calls:
            function_call_result = call_function(function_call, verbose=verbose)

            part = function_call_result.parts[0]
            response = part.function_response.response

            if response is None:
                raise Exception("Function call returned no response")
            
            if verbose: 
                print(f"-> {response}")
                
            tool_parts.append(part)

    if tool_parts:
        messages.append(
            types.Content(
                role="user",
                parts=tool_parts,
        )
    )

    return generated_content


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    iters = 0
    args = sys.argv[1:]
    flags_list = []
    prompt_list = []
    for arg in args:
        if arg.startswith("--"):
            flags_list.append(arg)
        else: 
            prompt_list.append(arg)

    verbose = "--verbose" in flags_list

    if len(prompt_list) == 0:
        print("Provide a prompt")
        sys.exit(1)
    else: 
        prompt = prompt_list[0]

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]

    while iters < MAX_ITERS:
        iters += 1
        try:
            response = generate_content_step(client, messages, verbose)

            if not response.function_calls and response.text:
                print("Final response:")
                print(response.text)
                break
        
        except Exception as e:
            print(f"Error in generate_content_step: {e}")
            break
        
    if iters >= MAX_ITERS and (not response or not response.text):
        print(f"Maximum iterations ({MAX_ITERS}) reached.")
    



if __name__ == "__main__":
    main()
