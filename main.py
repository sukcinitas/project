import sys
import os
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions
from functions.call_functions import call_afunction

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("Api key is not found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20): 
    object = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]),
    )
    if len(object.candidates):
        for el in object.candidates:
            messages.append(el.content)

    usage = object.usage_metadata
    if args.verbose:
        if usage != None:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {usage.prompt_token_count}")
            print(f"Response tokens: {usage.candidates_token_count}")
        else:
            raise RuntimeError('API request failed')

    results = []
    if object.function_calls:
        for function_call in object.function_calls:
            function_call_result = call_afunction(function_call)

            print("RESULT PART:", function_call_result.parts[0])
            print("HAS function_response?", function_call_result.parts[0].function_response is not None)

            if len(function_call_result.parts) == 0:
                raise Exception("Empty result parts")
            else:
                result = function_call_result.parts[0].function_response.response
                if result == None:
                    raise Exception("No result")
                else:
                    if (args.verbose):
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                    results.append(function_call_result.parts[0])
        messages.append(types.Content(role="user", parts=results))
    else:
        print(object.text)
        break

else:
    print("Maximum number of iterations")
    sys.exit(1)

def main():
    print("Hello from project!")

if __name__ == "__main__":
    main()
