import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # This is to include the 'args.user_prompt'

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("no api_key available")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    for attempt in range(20):
        result = generate_content(client, messages, args.verbose)
        if result is not None:
            break
    else:
        print("gave up after 20 attempts")
        sys.exit(1)
    

def generate_content(client: OpenAI, messages: list, verbose: bool) -> str | None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions,
    )
    
    if response.usage is None:
        raise RuntimeError("No usage for this reponse")

    if verbose:
        
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose)
            if not result_message["content"]:
                raise Exception("no content read within result")
            if verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)
    else:
        print(message.content)
        return "Process complete"

if __name__ == "__main__":
    main()
