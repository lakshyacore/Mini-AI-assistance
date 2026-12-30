# Mini AI Assistant

A locally running AI assistant built with Python, Flask and Ollama. The application features an interactive chat interface and intelligent tool calling, allowing the AI to perform calculations, search project files, retrieve the current time and summarize text.

## Features

- **AI Chat Interface:** Interact with a locally running AI model through a web-based chat interface.
- **Calculator:** Perform mathematical calculations using a restricted and safe evaluation system.
- **Workspace File Search:** Search for information within files in the designated workspace directory.
- **Time Tool:** Retrieve the current date and time in Indian Standard Time.
- **Text Summarization:** Generate concise summaries of user-provided text using local AI.
- **Automatic Tool Calling:** The AI selects and executes the appropriate available tool based on the user's request.
- **Responsive Design:** Access the assistant through a clean, responsive web interface.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework and API |
| Ollama | Local AI model runtime |
| Qwen 2.5 1.5B | Language model |
| HTML | Frontend structure |
| CSS | Interface styling |
| JavaScript | Frontend functionality |

## Requirements

- Python 3.10 or newer
- Git
- Ollama
- 8 GB RAM recommended

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/lakshyacore/Mini-Ai-assistant.git
cd Mini-Ai-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

Download the required language model:

```bash
ollama pull qwen2.5:1.5b
```

### 5. Start the Application

Ensure Ollama is running, then execute:

```bash
python app.py
```

### 6. Access the Assistant

Open the following address in your browser:

http://127.0.0.1:5000

The application is now ready to use.

## Project Structure

```text
Mini-AI-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   ├── file_search.py
│   ├── time_tool.py
│   └── summarizer.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── workspace/
    └── notes.txt
```

## Security Considerations

- Mathematical expressions are evaluated using restricted operations rather than unrestricted Python execution.
- File searches are limited to the designated workspace directory.
- Tool execution is restricted to predefined, allowlisted functions.
- The application does not provide arbitrary shell command execution.
- AI inference runs locally through Ollama without requiring an OpenAI API key.

## AI Model

The application uses Qwen 2.5 1.5B through Ollama.

The model runs locally on the user's machine. Ollama and the required model must be installed separately before running the application.

## Future Development

Potential improvements include:

- Conversation history and persistence.
- Additional AI-powered tools.
- Enhanced error handling.
- Improved interface and accessibility.
- Expanded local AI capabilities.

## Author

**Lakshya**

Developed as a local AI assistant project to explore Python, backend development, local language models and AI tool integration.