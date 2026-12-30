from flask import Flask, request, jsonify, render_template
import requests
import json

from tools.calculator import calculate
from tools.file_search import search_files
from tools.time_tool import get_current_time
from tools.summarizer import summarize_text


app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"


# Tools the AI is allowed to use
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression to calculate."
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_files",
            "description": "Search for information in project workspace files.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Text to search for."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current date and time in Indian Standard Time.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "summarize_text",
            "description": "Summarize a long piece of text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text that needs summarizing."
                    }
                },
                "required": ["text"]
            }
        }
    }
]


# Only these approved functions can execute
AVAILABLE_FUNCTIONS = {
    "calculate": calculate,
    "search_files": search_files,
    "get_current_time": get_current_time,
    "summarize_text": summarize_text
}


def execute_tool(tool_name, arguments):
    """Execute only an approved tool with validated arguments."""

    if tool_name not in AVAILABLE_FUNCTIONS:
        return "Error: This tool is not allowed."

    if not isinstance(arguments, dict):
        return "Error: Invalid tool arguments."

    try:
        if tool_name == "calculate":
            expression = arguments.get("expression")
            if not isinstance(expression, str):
                return "Error: Invalid mathematical expression."
            return str(calculate(expression))

        elif tool_name == "search_files":
            query = arguments.get("query")
            if not isinstance(query, str):
                return "Error: Invalid search query."
            return str(search_files(query))

        elif tool_name == "get_current_time":
            return str(get_current_time())

        elif tool_name == "summarize_text":
            text = arguments.get("text")
            if not isinstance(text, str):
                return "Error: Invalid text."
            return str(summarize_text(text))

    except Exception:
        app.logger.exception("Tool execution failed")
        return "Error: The requested tool could not be executed."


def ask_ai(user_message):
    """Send a message to Ollama and handle AI tool calls."""

    messages = [
        {
            "role": "system",
            "content": (
                "You are Mini AI Assistant, a helpful local AI assistant. "
                "Use the available tools whenever a user request requires "
                "calculation, workspace file searching, current time, or "
                "text summarization. Never claim a tool was used unless "
                "you actually called it. Never invent tool results. "
                "Do not attempt to execute arbitrary code or commands."
            )
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    # Limit tool-calling rounds to prevent endless loops
    for _ in range(5):

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": messages,
                "tools": TOOLS,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        assistant_message = result.get("message", {})

        if not assistant_message:
            return "The AI returned an empty response."

        tool_calls = assistant_message.get("tool_calls", [])

        # If the AI did not request a tool, return its answer
        if not tool_calls:
            return assistant_message.get(
                "content", "I could not generate a response."
            )

        # Add the AI's tool-call message to conversation history
        messages.append(assistant_message)

        # Execute each requested approved tool
        for tool_call in tool_calls:

            function_data = tool_call.get("function", {})
            tool_name = function_data.get("name")
            arguments = function_data.get("arguments", {})

            # Handle arguments if returned as a JSON string
            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments)
                except json.JSONDecodeError:
                    arguments = {}

            tool_result = execute_tool(tool_name, arguments)

            # Return the result to the AI
            messages.append({
                "role": "tool",
                "name": tool_name or "unknown",
                "content": str(tool_result)
            })

    return "The assistant reached its tool-calling limit. Please try again."


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        if not data or not isinstance(data.get("message"), str):
            return jsonify({
                "error": "Please provide a valid message."
            }), 400

        user_message = data["message"].strip()

        if not user_message:
            return jsonify({
                "error": "Message cannot be empty."
            }), 400

        if len(user_message) > 15000:
            return jsonify({
                "error": "Message is too long."
            }), 400

        assistant_reply = ask_ai(user_message)

        return jsonify({
            "reply": assistant_reply
        })

    except requests.exceptions.Timeout:
        return jsonify({
            "error": "AI response timed out. Please try again."
        }), 504

    except requests.exceptions.RequestException:
        app.logger.exception("Ollama connection failed")
        return jsonify({
            "error": "Could not connect to Ollama. Make sure it is running."
        }), 503

    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "Something went wrong."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
