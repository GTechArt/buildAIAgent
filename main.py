import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

model_name = "gemini-2.5-flash"

# user input
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

# define Types
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

# send prompt
response = client.models.generate_content(model=model_name, contents=messages,
                                          config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

# Displaying
if args.verbose:    
    print(f"User prompt: {args.user_prompt}")
    if response.usage_metadata != None:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    else:
        raise RuntimeError("ERROR: response.usage_metadata is None")
    
    if response.function_calls != None:
        function_call = response.function_calls
        print("Functions Called:")

        for e in function_call:
            function_call_result = call_function(e, args.verbose)
            if len(function_call_result.parts) == 0:
                raise Exception("Error content.parts is empty")

            if function_call_result.parts[0].function_response == None:
                raise Exception("Error function_response = None")

            if function_call_result.parts[0].function_response.response == None:
                raise Exception("Error function_response.response = None")
        
            print(f"-> {function_call_result.parts[0].function_response.response}")
    

if response.text != None:
    print("Response:")
    print(response.text)



