import os
import sys
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERS
from print_history import print_history


def main():
    print("Hello from ai-agent!")
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")    


    for _ in range(MAX_ITERS):
        try: 
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    # this doesn't need to be inside the for loop
    # the point of the for loop is for the model to keep generating responses until it reaches it's final encapsulating response
    # the generate_content function creates a message or result_message each time, but these aren't shown to the user, only added to the messages list
    # this allows each call of generate_content to remember previous pieces of info and build on that
    # if model still needs more info, it does a tool call in generate_content and generate_content returns None - thus if final_response check fails
    # if the model has enough info in messages list, generate_content returns the message.content string - thus if final_response check passes, and the final response is printed

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)


def generate_content(client: OpenAI, messages: list, verbose: bool) -> str | None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    if not response.usage:
        raise RuntimeError("The API request failed")

    if verbose:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print_history(messages)
    
    message = response.choices[0].message
    messages.append(message)

    # this block asks whether the model requested any tools at all. if not, it prints the text answer and exits the function
    # without this block, any non-tool answers would raise an error with the for loop below
    if not message.tool_calls:
        return message.content

    for tool_call in message.tool_calls:
        # this check asks whether the particular tool call is a function call. JSON schemas allow for other tool call types, although function is the most common type
        if tool_call.type != "function":
            continue
        result_message = call_function(tool_call, verbose)
        # better to raise a RuntimeError than a vague Exception below
        # if there isn't a "content" key in the result_message dict (or it's empty), then an empty result_message.get("content") returns None, whereas an empty result_message["content"] returns a KeyError
        # square brackets means 'this key must exist'; .get() means 'give me the value if it's there, otherwise a default' and that default is None
        if not result_message.get("content"):
            raise RuntimeError(f"Empty function response for {tool_call.function.name}")
        if verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)
    return None



if __name__ == "__main__":
    main()
