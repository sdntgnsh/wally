# Chat Service with Recursive Function Calling

This module implements a recursive function calling system for OpenAI's API that automatically handles multiple tool calls until no more function calls are needed.

## Features

- **Recursive Function Calling**: Automatically continues calling the OpenAI API until all tool calls are resolved
- **Error Handling**: Robust error handling for JSON parsing, function execution, and API errors
- **Flexible Input**: Supports both standard chat message format and OpenAI Responses API format
- **Iteration Limits**: Prevents infinite loops with configurable maximum iterations
- **Complete Response Tracking**: Maintains full conversation history including reasoning steps

## Functions

### `run_openai_chat(input_messages: list[dict]) -> dict`

Main function that implements recursive function calling.

**Parameters:**
- `input_messages`: List of conversation messages in either format:
  - Standard chat format: `{"role": "user", "content": "message"}`
  - Responses API format: `{"role": "user", "type": "message", "content": "message"}`

**Returns:**
- Dictionary containing:
  - `response`: Final OpenAI response object
  - `conversation`: Complete conversation history
  - `final_message`: Final text response from the model
  - `error`: Error message (if any error occurred)

### `simple_chat(user_message: str) -> str`

Simplified interface for single-message conversations.

**Parameters:**
- `user_message`: User's input message as a string

**Returns:**
- AI's final response as a string

## Usage Examples

### Basic Usage

```python
from chat_service import simple_chat

# Simple one-off question
response = simple_chat("Find me laptops under $1000")
print(response)
```

### Advanced Usage with Full Control

```python
from chat_service import run_openai_chat

# Complex conversation with system message
messages = [
    {
        "role": "system", 
        "content": "You are a helpful shopping assistant."
    },
    {
        "role": "user",
        "content": "I need a laptop for gaming. Search for options and recommend the best one."
    }
]

result = run_openai_chat(messages)

if "error" in result:
    print(f"Error: {result['error']}")
else:
    print(f"Final response: {result['final_message']}")
    print(f"Total conversation steps: {len(result['conversation'])}")
```

## How It Works

1. **Initial Call**: Makes first API call with user messages and available tools
2. **Function Detection**: Checks response for function calls
3. **Function Execution**: Executes each function call and collects results
4. **Response Integration**: Adds function results back to conversation
5. **Iteration**: Repeats process until no more function calls are needed
6. **Final Response**: Returns complete conversation and final model response

## Function Call Flow

```
User Message
     ↓
OpenAI API Call
     ↓
Response Contains Function Calls?
     ↓ Yes                    ↓ No
Execute Functions          Return Final Response
     ↓
Add Results to Conversation
     ↓
OpenAI API Call (continue conversation)
     ↓
(Repeat until no function calls)
```

## Error Handling

The system handles several types of errors:

- **JSON Parsing Errors**: Invalid function arguments
- **Function Execution Errors**: Errors during tool execution
- **API Errors**: OpenAI API call failures
- **Infinite Loop Prevention**: Maximum iteration limit (default: 10)

## Configuration

### Environment Variables

Make sure to set your OpenAI API key:

```bash
OPENAI_API_KEY=your_api_key_here
```

### Available Tools

The system uses tools defined in `tools/registry.py`:
- `search_product`: Search for products
- `get_product_details_by_id`: Get detailed product information
- `run_recommendation_pipeline`: Get product recommendations
- `search_location`: Search for store locations
- `update_shopping_list`: Manage shopping lists

## Testing

Run the example usage:

```bash
python chat_service.py
```

This will demonstrate both simple and complex usage patterns with the available tools. 