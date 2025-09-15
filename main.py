import sys
import os
from dotenv import load_dotenv
import argparse
from google import genai
from google.genai import types



def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="AI Code Assistant: Ask questions or get code suggestions from Gemini AI")
    parser.add_argument("prompt", type=str, nargs="?", help="Your prompt to the AI")
    parser.add_argument("--max_tokens", type=int, default=80,help="Maximum number of output tokens (default: 60)")
    
    args = parser.parse_args()

    if not args.prompt:
        parser.print_help()
        return
    user_prompt = f"{args.prompt}\n\nPlease have a complete answer with no cut off sentences using {args.max_tokens} tokens."

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    # request = types.GenerationRequest(
    #     model="gemini-2.0-flash-001",
    #     prompt=user_prompt,
    #     max_output_length=args.max_tokens
    # )
    # response = client.models.generate_content(request)

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents=user_prompt,
        config=types.GenerateContentConfig(
            max_output_tokens=args.max_tokens,
        ),
    )

    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")
    print(response.text)


if __name__ == "__main__":
    main()
