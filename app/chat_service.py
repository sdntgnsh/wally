import json
# from app.tools.registry import FUNCTION_DEFINITIONS
from openai import OpenAI 
from dotenv import load_dotenv
import os
# from app.tools.registry import FUNCTION_DEFINITIONS
from app.runner import call_function

from pathlib import Path
tools_path = Path(__file__).parent / "tools.json"


with tools_path.open("r", encoding="utf-8") as f:
    FUNCTION_DEFINITIONS = json.load(f)


FUNCTION_DEFINITIONS_MAP = {
    tool["function"]["name"]: tool["function"]
    for tool in FUNCTION_DEFINITIONS
}
# Deduplicate tools by their "name"
unique_serialized = set()
deduped_tools = []

for tool in FUNCTION_DEFINITIONS:
    serialized = json.dumps(tool, sort_keys=True)
    if serialized not in unique_serialized:
        unique_serialized.add(serialized)
        deduped_tools.append(tool)

FUNCTION_DEFINITIONS = deduped_tools

print(f"Loaded {len(FUNCTION_DEFINITIONS)} tools (deduplicated)")



def get_openai_client() -> OpenAI:
    load_dotenv(override=True)
    openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    return openai_client


def process_message(message: str) -> str:
    
    return [{"role": "user", "content": message}]
def run_openai_chat(input_messages: list[dict]) -> dict:
    """
    Recursively call OpenAI API until no more tool calls are needed,
    with a safeguard against infinite loops.

    Args:
        input_messages: List of conversation messages

    Returns:
        Final response from the model
    """
    print("Starting new chat process...")
    client = get_openai_client()
    conversation = list(input_messages)
    
    response = None
    max_iterations = 3
    iteration = 0

    while iteration < max_iterations:
        print(f"\n--- Iteration {iteration + 1} of {max_iterations} ---")

        tool_choice = "auto"
        if iteration > 5:
            print("INFO: Nearing max iterations. Forcing a text response.")
            tool_choice = "none"

        try:
            print("INFO: Sending request to OpenAI API...")
            response = client.chat.completions.create(
                model="gpt-4.1",
                messages=conversation,
                tools=FUNCTION_DEFINITIONS,
                tool_choice=tool_choice,
            )
            
            response_message = response.choices[0].message
            tool_calls = response_message.tool_calls

            # Convert response message to dictionary format
            message_dict = {
                "role": response_message.role,
                "content": response_message.content
            }
            if tool_calls:
                message_dict["tool_calls"] = [
                    {
                        "id": tc.id,
                        "type": tc.type,
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    }
                    for tc in tool_calls
                ]
            
            conversation.append(message_dict)

            if not tool_calls:
                print("INFO: No more tool calls. Final response received.")
                break

            print(f"INFO: Model requested {len(tool_calls)} tool call(s).")
            for tool_call in tool_calls:
                function_name = tool_call.function.name
                print(f"INFO: Calling function: {function_name}")

                try:
                    function_args = json.loads(tool_call.function.arguments)

                    # Get required parameters from the tool schema
                    required_args = FUNCTION_DEFINITIONS_MAP.get(function_name, {}).get("parameters", {}).get("properties", {}).keys()
                    missing_args = [arg for arg in required_args if arg not in function_args]

                    if missing_args:
                        print(f"WARNING: Missing required arguments: {missing_args}")
                        missing_prompt = (
                            f"To call `{function_name}`, I need the following missing info: {', '.join(missing_args)}. "
                            f"Can you please provide it?"
                        )

                        # Respond with an empty tool message to satisfy API requirements
                        conversation.append(
                            {
                                "tool_call_id": tool_call.id,
                                "role": "tool",
                                "name": function_name,
                                "content": f"Error: Missing required argument(s): {', '.join(missing_args)}",
                            }
                        )

                        # Now ask user for missing information
                        conversation.append({"role": "assistant", "content": missing_prompt})
                        break  # Let the loop restart after asking the user

                    # Call the actual function
                    function_response = call_function(function_name, function_args)
                    print(f"INFO: Function '{function_name}' executed. Appending result.")

                    conversation.append(
                        {
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": function_name,
                            "content": json.dumps(function_response),
                        }
                    )

                except Exception as e:
                    print(f"ERROR: Executing function '{function_name}' failed: {e}")
                    conversation.append(
                        {
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": function_name,
                            "content": f"Error executing function: {str(e)}",
                        }
                    )

        except Exception as e:
            return {"error": f"API call failed: {str(e)}", "conversation": conversation}
        
        iteration += 1

    if iteration >= max_iterations:
        print("ERROR: Maximum iterations reached. Exiting to prevent infinite loop.")
        return {
            "error": "Maximum iterations reached - possible infinite loop in function calls",
            "conversation": conversation
        }

    final_message = response.choices[0].message.content if response else None
    print("\n--- Process Complete ---")
    return {
        "response": response,
        "conversation": conversation,
        "final_message": final_message,
    }


def simple_chat(user_message: str) -> str:
    """
    Simple chat interface that takes a user message and returns the AI's response.
    
    Args:
        user_message: The user's input message
        
    Returns:
        The AI's final response as a string
    """
    messages = [
        {
            "role": "user",
            "content": user_message
        }
    ]
    
    result = run_openai_chat(messages)
    
    if "error" in result:
        return f"Error: {result['error']}"
    
    return result.get("final_message", "No response received")


def example_usage():
    """
    Example of how to use the recursive function calling.
    """
    # Example 1: Simple message
    print("=== Example 1: Simple Chat ===")
    response = simple_chat("Hello, can you help me find some products?")
    print(f"Response: {response}")
    
    # Example 2: Complex conversation with tool calls
    print("\n=== Example 2: Product Search ===")
    messages = [
        {
            "role": "system", 
            "content": "You are a helpful shopping assistant. Use the available tools to help users find products."
        },
        {
            "role": "user",
            "content": "I need to find a laptop under $1000. Can you search for some options and then recommend the best one?"
        }
    ]
    
    result = run_openai_chat(messages)
    print(result)
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print(f"Final response: {result.get('final_message', 'No response')}")
        print(f"Total conversation items: {len(result['conversation'])}")

def run_openai_chat2(messages: list[dict]) -> dict:
    """
    Run OpenAI chat with system prompt.
    """
    client = get_openai_client()
    print(messages)
    completion= client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        tools=FUNCTION_DEFINITIONS,
        tool_choice="auto",
    )
    
    if not completion.choices[0].message.tool_calls:
        assistant_message = {
            "role": "assistant",
            "content": completion.choices[0].message.content
        }
        messages.append(assistant_message)
    else:
        for tool_call in completion.choices[0].message.tool_calls:
            assistant_message = {
            "role": "assistant",
            "content": completion.choices[0].message.content,
            "tool_calls": [{
                "id": tool_call.id,
                "type": tool_call.type,
                "function": {
                    "name": tool_call.function.name,
                    "arguments": tool_call.function.arguments
                }
            }]
            }
            messages.append(assistant_message)
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            function_response = call_function(function_name, function_args)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(function_response)
            })
            break
    
    return messages

      





if __name__ == "__main__":
    example_usage()
    
