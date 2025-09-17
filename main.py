import sys
import os
from dotenv import load_dotenv
import argparse
from google import genai
from google.genai import types

from prompts import system_prompt

from call_function import available_functions, call_function


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="AI Code Assistant: Ask questions or get code suggestions from Gemini AI")
    parser.add_argument("prompt", type=str, nargs="?", help="Your prompt to the AI")
    parser.add_argument("--max_tokens", type=int, default=800,help="Maximum number of output tokens (default: 80)")
    parser.add_argument("--verbose", action="store_true", help="See token usage as part of output (default: False)")

    # subparsers = parser.add_subparsers(dest="command")
    # help_parser = subparsers.add_parser("help", help="Show help message")


    args = parser.parse_args()

    if not args.prompt:
        parser.print_help()
        return


    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = f"{args.prompt}\n\nPlease have a complete answer with no cut off sentences using {args.max_tokens} tokens."

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=user_prompt)]
        )
    ]

    if args.verbose:
        print(f"User prompt: {user_prompt}\n")

    generate_content(client, messages, args.verbose, args.max_tokens)



def generate_content(client,messages, verbose, max_tokens):
    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents=messages,
        config=types.GenerateContentConfig(
            max_output_tokens=max_tokens,
            tools=[available_functions], 
            system_instruction=system_prompt
        )
    )

    if not response.function_calls:
        print(response.text)
        return
    

    # if verbose:
    #     print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    #     print("Response tokens:", response.usage_metadata.candidates_token_count)
    #     print("Response:")
    # if not response.function_calls:
    #     print(response.text)

    for call in response.function_calls:
        tool_response = call_function(call, verbose=verbose)
        followup = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=[*messages, tool_response],
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )
        print(followup.text)
        # print(f"Calling function: {call.name}({call.args})")



if __name__ == "__main__":
    main()
