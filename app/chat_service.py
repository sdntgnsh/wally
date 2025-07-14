import json
from tools.registry import FUNCTION_DEFINITIONS
from openai import OpenAI 
from dotenv import load_dotenv
import os
from runner import call_function

def get_openai_client() -> OpenAI:
    load_dotenv()
    openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    return openai_client


def run_openai_chat(input_messages: list[dict]) -> dict:
    """
    Recursively call OpenAI API until no more tool calls are needed.
    
    Args:
        input_messages: List of conversation messages
        
    Returns:
        Final response from the model
    """
    client = get_openai_client()
    
    # Convert input messages to proper format if needed
    conversation = []
    for msg in input_messages:
        if isinstance(msg, dict):
            if "role" in msg and "content" in msg:
                # Standard chat message format - convert to responses API format
                conversation.append({
                    "role": msg["role"],
                    "type": "message", 
                    "content": msg["content"]
                })
            else:
                # Already in responses API format
                conversation.append(msg)
        else:
            conversation.append(msg)
    
    response = None
    max_iterations = 10  # Prevent infinite loops
    iteration = 0
    
    while iteration < max_iterations:
        try:
            # Make API call
            if response is None:
                # First call
                response = client.responses.create(
                    model="gpt-4.1",
                    input=conversation,
                    tools=FUNCTION_DEFINITIONS,
                    tool_choice="auto",
                )
            else:
                # Subsequent calls using previous response ID
                response = client.responses.create(
                    model="gpt-4.1", 
                    input=conversation,
                    tools=FUNCTION_DEFINITIONS,
                    tool_choice="auto",
                    previous_response_id=response.id,
                )
            
            # Check for function calls in the response
            function_calls = [item for item in response.output if item.type == "function_call"]
            
            if not function_calls:
                # No function calls - we're done
                break
                
            # Process each function call
            for function_call in function_calls:
                try:
                    # Extract function details
                    function_name = function_call.name
                    function_args = json.loads(function_call.arguments)
                    
                    # Call the function
                    result = call_function(function_name, function_args)
                    
                    # Add function result to conversation
                    conversation.append({
                        "type": "function_call_output",
                        "call_id": function_call.call_id,
                        "output": str(result)
                    })
                    
                except json.JSONDecodeError as e:
                    # Handle malformed JSON in function arguments
                    conversation.append({
                        "type": "function_call_output", 
                        "call_id": function_call.call_id,
                        "output": f"Error: Invalid JSON arguments - {str(e)}"
                    })
                except Exception as e:
                    # Handle function execution errors
                    conversation.append({
                        "type": "function_call_output",
                        "call_id": function_call.call_id, 
                        "output": f"Error executing function: {str(e)}"
                    })
            
            # Add any reasoning or other response items to conversation
            for item in response.output:
                if item.type in ["reasoning", "message"]:
                    conversation.append(item.model_dump())
                elif item.type == "function_call":
                    conversation.append(item.model_dump())
                    
        except Exception as e:
            # Handle API errors
            return {
                "error": f"API call failed: {str(e)}",
                "conversation": conversation
            }
            
        iteration += 1
    
    if iteration >= max_iterations:
        return {
            "error": "Maximum iterations reached - possible infinite loop in function calls",
            "response": response,
            "conversation": conversation
        }
    
    # Return the final response
    return {
        "response": response,
        "conversation": conversation,
        "final_message": response.output_text if hasattr(response, 'output_text') else None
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



if __name__ == "__main__":
    example_usage()
    
