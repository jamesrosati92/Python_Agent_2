import argparse
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Import the hard-coded system prompt
from prompts import system_prompt

# Import available functions
from call_function import available_functions

# Import the call_function function
from call_function import call_function


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    # Loop the call to generate_content so that the agent can perform a multi-step task
    # Limit the number of iterations to avoid infinite looping
    # and to limit the required tokens
    # Store responses so that the model is aware of them
    for i in range(20):
        new_message, tool_results = generate_content(client, messages, args.verbose)
        if new_message.candidates:
            for candidate in new_message.candidates:
                messages.append(candidate.content)
        # Append the results of any function calls to the list of messages
        messages.append(types.Content(role="user", parts=tool_results))

        # Break or return when the task is complete (i.e. when there are no function_calls)
        if not new_message.function_calls:
            return new_message.text

    # If the 20 iterations complete with no solution, print an error message
    print("Error: Maximum iterations reached without a final answer.")
    sys.exit(1)


    # generate_content(client, messages, args.verbose)


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0),
    )
    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")

    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)


    # Check for function calls in the response
    # Iterate over the list of function calls and print the names and args
    function_responses = []
    if response.function_calls:

	# List the function results
        
        for function_call in response.function_calls:
            call_function_result = call_function(function_call, verbose)

	    # Check that .parts is not None
            if call_function_result.parts == None:
                raise Exception(".parts is None")

	    # Check that .parts[0].function_reponse is not None
            if call_function_result.parts[0].function_response == None:
                raise Exception(".parts[0].function_response is None")

	    # Check that .parts...response is not None
            if call_function_result.parts[0].function_response.response == None:
                raise Exception(".parts...response is None")

	    # Append .parts[0] to function_responses
            function_responses.append(call_function_result.parts[0])
            if verbose:
                print(f"-> {call_function_result.parts[0].function_response.response}")
            # print(f'Calling function: {function_call.name}({function_call.args})')
        return response, function_responses

    else:
        return response, function_responses


if __name__ == "__main__":
    main()
