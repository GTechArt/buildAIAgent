import sys
import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import *

def model_generate_content(client, model_name, messages):
    return client.models.generate_content(model=model_name, contents=messages,
                                            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))


def main():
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

    response = None

    for _ in range(20):
    # send prompt
        response = model_generate_content(client, model_name, messages)

        for candidate in response.candidates:
            messages.append(candidate.content)

        function_responses = []
        if not response.function_calls:
            print("Response:")
            print(response.text)
            break

        for function_call  in response.function_calls:
            result = call_function(function_call, args.verbose)
            function_responses.append(result.parts[0])
            
        messages.append(types.Content(role="tool", parts=function_responses))
    
    # Si on arrive ici, c'est que le break n'a jamais été exécuté
    else:
        print("Maximum iterations reached")
        sys.exit(1)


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

            print(f"-> {function_responses.parts[0].function_response.response}") 
        

    if response.text != None:
        print("Response:")
        print(response.text)

main()